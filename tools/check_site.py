"""Pre-launch checks for the static site: SEO tags, headings, images,
structured data, duplicate ids and broken internal links.

Run from the project root:  python3 tools/check_site.py
Add --launch to also fail on leftover placeholders (example domain, dummy phone).
"""

import json
import re
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
PAGES = sorted([*ROOT.glob("*.html"), *(ROOT / route / "index.html" for route in ("collections", "contact", "exhibitions", "our-story", "our-team"))])
PLACEHOLDER_MARKERS = ["utsaaha.example", "90000 00000", "9000000000", "placeholders/"]


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.title = ""
        self._in = None
        self.meta = {}
        self.links = []  # (attr, url)
        self.canonical = None
        self.h1 = 0
        self.ids = []
        self.imgs = []
        self.jsonld = []
        self.lang = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "title":
            self._in = "title"
        elif tag == "script" and a.get("type") == "application/ld+json":
            self._in = "jsonld"
            self.jsonld.append("")
        elif tag == "h1":
            self.h1 += 1
        if tag == "meta":
            key = a.get("name") or a.get("property")
            if key:
                self.meta[key] = a.get("content", "")
        if tag == "link" and a.get("rel") == "canonical":
            self.canonical = a.get("href")
        if tag == "img":
            self.imgs.append(a)
        for attr in ("href", "src"):
            if attr in a and tag != "base":
                self.links.append(a[attr])

    def handle_endtag(self, tag):
        if tag in ("title", "script"):
            self._in = None

    def handle_data(self, data):
        if self._in == "title":
            self.title += data
        elif self._in == "jsonld":
            self.jsonld[-1] += data


def local_target(url, base):
    """Return the local file a relative URL points at, or None for external ones."""
    parsed = urlparse(url)
    if parsed.scheme or url.startswith(("#", "mailto:", "tel:", "//", "data:")):
        return None
    path = parsed.path
    if not path:
        return None
    target = (ROOT / path.lstrip("/")) if path.startswith("/") else (base / path)
    if target.is_dir():
        target = target / "index.html"
    return target


def main():
    launch = "--launch" in sys.argv
    errors, warnings = [], []
    titles, descs = {}, {}

    for page in PAGES:
        name = page.name
        html = page.read_text(encoding="utf-8")
        p = Page()
        p.feed(html)
        is_404 = name == "404.html"

        if not p.lang:
            errors.append(f"{name}: <html> has no lang")
        if p.h1 != 1:
            errors.append(f"{name}: expected one <h1>, found {p.h1}")
        dupes = {i for i in p.ids if p.ids.count(i) > 1}
        if dupes:
            errors.append(f"{name}: duplicate ids {sorted(dupes)}")

        t = p.title.strip()
        if not t:
            errors.append(f"{name}: missing <title>")
        elif not is_404 and not 25 <= len(t) <= 70:
            warnings.append(f"{name}: title is {len(t)} chars (aim for 25-70)")
        titles.setdefault(t, []).append(name)

        if not is_404:
            d = p.meta.get("description", "")
            if not 70 <= len(d) <= 165:
                warnings.append(f"{name}: meta description is {len(d)} chars (aim for 70-165)")
            descs.setdefault(d, []).append(name)
            if not p.canonical:
                errors.append(f"{name}: missing canonical link")
            for key in ("og:title", "og:description", "og:url", "og:image", "twitter:card"):
                if not p.meta.get(key):
                    errors.append(f"{name}: missing {key}")
            if p.canonical and p.meta.get("og:url") != p.canonical:
                errors.append(f"{name}: og:url does not match canonical")
            if not p.jsonld:
                warnings.append(f"{name}: no JSON-LD structured data")

        for block in p.jsonld:
            try:
                json.loads(block)
            except json.JSONDecodeError as exc:
                errors.append(f"{name}: invalid JSON-LD ({exc})")

        for img in p.imgs:
            if "src" not in img:
                continue  # filled in by script, e.g. the gallery lightbox
            src = img["src"]
            if "alt" not in img:
                errors.append(f"{name}: <img src={src}> has no alt attribute")
            if not (img.get("width") and img.get("height")):
                warnings.append(f"{name}: <img src={src}> has no width/height (layout shift)")

        for url in p.links:
            target = local_target(url, page.parent)
            if target and not target.exists():
                errors.append(f"{name}: broken link {url}")

        if launch:
            for marker in PLACEHOLDER_MARKERS:
                if marker in html:
                    errors.append(f"{name}: placeholder '{marker}' still present")

    for t, pages in titles.items():
        if len(pages) > 1:
            errors.append(f"duplicate <title> on {pages}")
    for d, pages in descs.items():
        if d and len(pages) > 1:
            errors.append(f"duplicate meta description on {pages}")

    # Links inside the shared scripts and the stylesheet.
    for js in (ROOT / "assets" / "js").glob("*.js"):
        text = js.read_text(encoding="utf-8")
        for url in re.findall(r'(?:href|src)="([^"$]+)"', text):
            target = local_target(url, ROOT)
            if target and not target.exists():
                errors.append(f"{js.name}: broken link {url}")
        if launch:
            for marker in PLACEHOLDER_MARKERS:
                if marker in text:
                    errors.append(f"{js.name}: placeholder '{marker}' still present")
    css = ROOT / "assets" / "css" / "styles.css"
    for url in re.findall(r'url\("?([^")]+)"?\)', css.read_text(encoding="utf-8")):
        target = local_target(url, css.parent)
        if target and not target.exists():
            errors.append(f"styles.css: broken url({url})")

    # A malformed SVG (e.g. an unescaped "&") silently renders as nothing.
    for svg in [*ROOT.glob("*.svg"), *(ROOT / "assets").rglob("*.svg")]:
        try:
            ET.parse(svg)
        except ET.ParseError as exc:
            errors.append(f"{svg.relative_to(ROOT)}: invalid SVG ({exc})")

    # Every site carries the developer credit in its footer.
    footer_js = ROOT / "assets" / "js" / "footer.js"
    if footer_js.exists() and "praneel.sindhole.com" not in footer_js.read_text(encoding="utf-8"):
        errors.append("footer.js: missing the 'Made by Praneel S' credit")

    # Every indexable page should be in the sitemap.
    sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    for page in PAGES:
        if page.name != "404.html":
            loc = "/" if page.parent == ROOT and page.name == "index.html" else ("/" + page.parent.name + "/" if page.parent != ROOT else "/" + page.name)
            if not re.search(rf"<loc>[^<]*{re.escape(loc)}</loc>", sitemap):
                errors.append(f"sitemap.xml: {page.name} is missing")

    for w in warnings:
        print(f"WARN  {w}")
    for e in errors:
        print(f"ERROR {e}")
    print(f"\n{len(PAGES)} pages checked: {len(errors)} errors, {len(warnings)} warnings")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
