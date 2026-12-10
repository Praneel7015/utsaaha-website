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
"""

import hashlib
import re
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
    return fingerprint(text)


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
