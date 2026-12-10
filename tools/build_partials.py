"""Write the shared header and footer into every page, and fingerprint CSS/JS.

The header and footer live once, in tools/partials/. This script copies them
into each page between <!-- partial:NAME --> markers, so the HTML a browser or
search/AI crawler downloads already has the menu, footer and contact details:
no JavaScript needed and no layout jump while the page loads.

Run from the project root after editing a partial, the CSS or any JS:

    python3 tools/build_partials.py          # update the pages
    python3 tools/build_partials.py --check  # exit 1 if any page is out of date

In the partials, {{root}} is the path back to the site root ("" or "../"),
so links work on utsaaha.in, on a GitHub Pages sub-path and from a file.

It also writes data-driven lists into the pages (the exhibitions conducted so
far, from assets/data/exhibitions.json) so they are in the HTML for crawlers.
"""

import hashlib
import json
import re
from datetime import date
from html import escape
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PARTIALS = ROOT / "tools" / "partials"
NAMES = ("header", "footer")
PAGES = sorted([*ROOT.glob("*.html"), *ROOT.glob("*/index.html")])


def root_prefix(page: Path) -> str:
    if page.name == "404.html":
        return "/"  # served for any missing URL, at any depth
    depth = len(page.relative_to(ROOT).parts) - 1
    return "../" * depth


def render(name: str, page: Path, current: str) -> str:
    prefix = root_prefix(page)
    html = (PARTIALS / f"{name}.html").read_text(encoding="utf-8")
    html = html.replace('href="{{root}}"', f'href="{prefix or "./"}"')
    html = html.replace("{{root}}", prefix)
    if current:
        html = html.replace(
            f'data-page="{current}">', f'data-page="{current}" class="active" aria-current="page">'
        )
    return f"<!-- partial:{name} (edit tools/partials/{name}.html, then run tools/build_partials.py) -->\n{html}<!-- /partial:{name} -->"


def fingerprint(text: str) -> str:
    """Stamp CSS/JS links with ?v=<content hash> so the host can cache them for a
    year: any edit changes the stamp, so visitors always get the new file."""
    def stamp(match):
        attr, path = match.group(1), match.group(2)
        local = ROOT / re.sub(r"^(\.\./|/)+", "", path)
        if not local.is_file():
            return match.group(0)
        digest = hashlib.sha256(local.read_bytes()).hexdigest()[:8]
        return f'{attr}="{path}?v={digest}"'

    return re.sub(r'(href|src)="([^"?]*assets/(?:css|js)/[^"?]+\.(?:css|js))(?:\?v=[0-9a-f]+)?"', stamp, text)


MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def parse_date(value) -> tuple[int, int, int] | None:
    """(year, month, day) from 2026-12-20, 2026-12, 20/12/2026 or "December 2026"
    (day 0 when only the month is known). Keep in step with parseDate() in
    assets/js/past-sales.js."""
    text = str(value or "").strip()
    if m := re.fullmatch(r"(\d{4})-(\d{1,2})(?:-(\d{1,2}))?", text):
        y, mo, d = m.group(1), m.group(2), m.group(3) or 0
    elif m := re.fullmatch(r"(\d{1,2})[/.-](\d{1,2})[/.-](\d{4})", text):
        d, mo, y = m.groups()
    elif (m := re.fullmatch(r"([A-Za-z]{3,})\.?\s+(\d{4})", text)) and m.group(1)[:3].title() in MONTHS:
        y, mo, d = m.group(2), MONTHS.index(m.group(1)[:3].title()) + 1, 0
    else:
        return None
    return (int(y), int(mo), int(d)) if 1 <= int(mo) <= 12 else None


def month_year(value) -> str:
    p = parse_date(value)
    return date(p[0], p[1], 1).strftime("%B %Y") if p else str(value or "").strip()


def split_exhibitions(rows: list[dict]) -> tuple[list[dict], list[dict]]:
    """(done, upcoming) as the page shows them. Keep in step with split() in past-sales.js."""
    def upcoming(r):
        return re.match(r"(upcoming|coming|soon|planned|next)", str(r.get("status", "")).strip(), re.I)

    def gone(r):
        p = parse_date(r.get("date"))
        return bool(p and p[2]) and date(*p) < date.today()

    def key(r):
        p = parse_date(r.get("date"))
        return (p[0] * 10000 + p[1] * 100 + (p[2] or 32)) if p else float("inf")

    rows = [r for r in rows if r and any(str(v).strip() for v in r.values())]
    passed = sorted((r for r in rows if upcoming(r) and gone(r) and r.get("venue")), key=key, reverse=True)
    done = passed + [r for r in rows if not upcoming(r) and r.get("venue")]
    soon = sorted((r for r in rows if upcoming(r) and not gone(r)), key=key)
    return done, soon


def render_exhibitions(prefix: str) -> tuple[str, int, str]:
    """Both exhibition lists from assets/data/exhibitions.json, as plain HTML.
    Keep the markup in step with pastCard()/upcomingCard() in past-sales.js."""
    data = json.loads((ROOT / "assets" / "data" / "exhibitions.json").read_text(encoding="utf-8"))
    done, soon = split_exhibitions(data["exhibitions"])
    contact = f"{prefix}contact/?topic=exhibition"

    past_items = []
    for sale in done:
        meta = " · ".join(escape(m) for m in (sale.get("city", ""), month_year(sale["date"]) if sale.get("date") else "") if m)
        photo, ph = "", sale.get("photo", "")
        alt = f'alt="Utsaaha exhibition at {escape(sale["venue"])}" width="1200" height="900" loading="lazy" />'
        if ph.startswith(("http://", "https://")):
            photo = f'<picture><img src="{escape(ph)}" {alt}</picture>'
        elif ph:
            src = f"{prefix}assets/img/exhibitions/{escape(ph)}"
            photo = f'<picture><source srcset="{src}.webp" type="image/webp" /><img src="{src}.jpg" {alt}</picture>'
        past_items.append(f'          <li class="venue{" has-photo" if photo else ""}">{photo}<strong>{escape(sale["venue"])}</strong>'
                          + (f"<span>{meta}</span>" if meta else "") + "</li>")

    def event(title, meta, badge):
        span = f"<span>{escape(badge[1])}</span>" if badge[1] else ""
        return f"""          <article class="event{' event-empty' if title == 'New dates coming soon' else ''}">
            <div class="event-date"><div><strong>{escape(badge[0])}</strong>{span}</div></div>
            <div>
              <h3>{escape(title)}</h3>
              <p>{meta}</p>
            </div>
            <a class="btn btn-s btn-sm" href="{contact}">Get details</a>
          </article>"""

    events = []
    for ev in soon:
        p = parse_date(ev.get("date"))
        badge = (str(p[2]), MONTHS[p[1] - 1]) if p and p[2] else ("TBA", MONTHS[p[1] - 1] if p else "")
        when = "" if p else str(ev.get("date", "")).strip()
        parts = [ev.get("city", ""), when if when.upper() != "TBA" else "", ev.get("time", ""), ev.get("details", "")]
        meta = " · ".join(escape(x) for x in parts if x) or "Collections and artisan pieces"
        events.append(event(ev.get("venue") or "Venue to be announced", meta, badge))
    if not events:
        events.append(event("New dates coming soon", "Message us on WhatsApp to hear about the next exhibition first.", ("TBA", "")))
    return "\n".join(past_items), len(past_items), "\n".join(events)


def bake_data(text: str, page: Path) -> str:
    """Write data-driven blocks into the page so crawlers see them without JS."""
    if 'id="pastSales"' not in text:
        return text
    past, count, upcoming = render_exhibitions(root_prefix(page))
    text = re.sub(r'(<ol class="venue-list" id="pastSales">).*?(</ol>)',
                  lambda m: f"{m.group(1)}\n{past}\n        {m.group(2)}", text, flags=re.S)
    text = re.sub(r'(<div class="events" id="upcomingEvents">).*?(\n        </div>\n      </div>\n    </section>)',
                  lambda m: f"{m.group(1)}\n{upcoming}{m.group(2)}", text, flags=re.S)
    text = re.sub(r"(<span data-sale-count>)[^<]*(</span>)", rf"\g<1>{count}\g<2>", text)
    text = re.sub(r'(<section [^>]*id="past-sales")( hidden)?', lambda m: m.group(1) + ("" if count else " hidden"), text)
    return text


def build(page: Path) -> str:
    text = page.read_text(encoding="utf-8")
    match = re.search(r'<body[^>]*data-page="([^"]*)"', text)
    current = match.group(1) if match else ""
    for name, mount in (("header", '<div id="site-navigation"></div>'), ("footer", '<div id="site-footer"></div>')):
        block = render(name, page, current)
        pattern = re.compile(rf"<!-- partial:{name} .*?<!-- /partial:{name} -->", re.S)
        if pattern.search(text):
            text = pattern.sub(lambda _: block, text)
        elif mount in text:
            text = text.replace(mount, block)
    return fingerprint(bake_data(text, page))


def main() -> int:
    check = "--check" in sys.argv
    stale = []
    for page in PAGES:
        new = build(page)
        if new != page.read_text(encoding="utf-8"):
            stale.append(page.relative_to(ROOT))
            if not check:
                page.write_text(new, encoding="utf-8")
    if check and stale:
        print("Out of date (run python3 tools/build_partials.py):", *stale, sep="\n  ")
        return 1
    print(f"{'Checked' if check else 'Updated'} {len(PAGES)} pages" + ("" if check else f", {len(stale)} changed"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
