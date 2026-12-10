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


def month_year(value: str) -> str:
    """2026-12-20, 20/12/2026 or 20-12-2026 -> "December 2026"; other text as it is.
    Keep in step with formatDate() in assets/js/past-sales.js."""
    text = str(value).strip()
    m = re.fullmatch(r"(\d{4})-(\d{1,2})-(\d{1,2})", text) or re.fullmatch(r"(\d{1,2})[/.-](\d{1,2})[/.-](\d{4})", text)
    if not m:
        return text
    y, mo = (m.group(1), m.group(2)) if len(m.group(1)) == 4 else (m.group(3), m.group(2))
    return date(int(y), int(mo), 1).strftime("%B %Y") if 1 <= int(mo) <= 12 else text


def render_past_exhibitions(prefix: str) -> tuple[str, int]:
    """The exhibitions list from assets/data/exhibitions.json, as plain HTML.
    Keep in step with card() in assets/js/past-sales.js."""
    data = json.loads((ROOT / "assets" / "data" / "exhibitions.json").read_text(encoding="utf-8"))
    items = []
    for sale in (s for s in data["past"] if s.get("venue")):
        meta = [sale.get("city", "")]
        if sale.get("date"):
            meta.append(month_year(sale["date"]))
        meta_html = " · ".join(escape(m) for m in meta if m)
        photo = ""
        if sale.get("photo", "").startswith(("http://", "https://")):
            photo = (f'<picture><img src="{escape(sale["photo"])}" '
                     f'alt="Utsaaha exhibition at {escape(sale["venue"])}" width="1200" height="900" loading="lazy" /></picture>')
        elif sale.get("photo"):
            src = f"{prefix}assets/img/exhibitions/{escape(sale['photo'])}"
            photo = (f'<picture><source srcset="{src}.webp" type="image/webp" /><img src="{src}.jpg" '
                     f'alt="Utsaaha exhibition at {escape(sale["venue"])}" width="1200" height="900" loading="lazy" /></picture>')
        items.append(f'<li class="venue{" has-photo" if photo else ""}">{photo}<strong>{escape(sale["venue"])}</strong>'
                     + (f"<span>{meta_html}</span>" if meta_html else "") + "</li>")
    return "\n".join(f"          {i}" for i in items), len(items)


def bake_data(text: str, page: Path) -> str:
    """Write data-driven blocks into the page so crawlers see them without JS."""
    if 'id="pastSales"' not in text:
        return text
    items, count = render_past_exhibitions(root_prefix(page))
    text = re.sub(r'(<ol class="venue-list" id="pastSales">).*?(</ol>)',
                  lambda m: f"{m.group(1)}\n{items}\n        {m.group(2)}", text, flags=re.S)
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
