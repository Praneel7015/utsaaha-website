"""Write sitemap.xml from the pages themselves, with image entries.

    python3 tools/make_sitemap.py

Each indexable page (no noindex) is listed with its last change date from git
and the photos it shows, so Google Images can find the product, team and print
photos. Run it after adding or removing pages or images; tools/package_site.py
runs it for you.
"""

import re
import subprocess
from datetime import date
from html import unescape
from pathlib import Path
from urllib.parse import urljoin
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://utsaaha.in/"
PRIORITY = {"": "1.0", "collections/": "0.9", "our-team/": "0.8", "our-story/": "0.8", "exhibitions/": "0.7", "contact/": "0.6"}


def last_changed(path: Path) -> str:
    out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", str(path)], cwd=ROOT, capture_output=True, text=True).stdout.strip()
    return out or date.today().isoformat()


def main():
    entries = []
    for page in sorted([ROOT / "index.html", *ROOT.glob("*/index.html")]):
        html = page.read_text(encoding="utf-8")
        if re.search(r'<meta name="robots" content="[^"]*noindex', html):
            continue
        rel = "" if page.parent == ROOT else f"{page.parent.name}/"
        url = SITE + rel
        main_html = html[html.find("<main"):html.find("</main>")]
        images, seen = [], set()
        for m in re.finditer(r'<img [^>]*src="([^"]+\.(?:jpe?g|png))"[^>]*alt="([^"]*)"', main_html):
            src = urljoin(url, m.group(1))
            if src in seen or "/placeholders/" in src:
                continue
            seen.add(src)
            images.append(f"    <image:image><image:loc>{escape(src)}</image:loc><image:caption>{escape(unescape(m.group(2)))}</image:caption></image:image>")
        entries.append(
            f"  <url>\n    <loc>{url}</loc>\n    <lastmod>{last_changed(page)}</lastmod>\n    <priority>{PRIORITY.get(rel, '0.5')}</priority>\n"
            + ("\n".join(images) + "\n" if images else "")
            + "  </url>"
        )
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
        + "\n".join(entries)
        + "\n</urlset>\n"
    )
    (ROOT / "sitemap.xml").write_text(xml, encoding="utf-8")
    print(f"sitemap.xml: {len(entries)} pages, {xml.count('<image:image>')} images")


if __name__ == "__main__":
    main()
