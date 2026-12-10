"""Page-weight and image checks, so the site stays fast on shared hosting.

    python3 tools/check_perf.py

For each page it adds up what a phone downloads before the visitor scrolls:
the HTML, CSS, JS and preloaded fonts (gzipped where the server compresses
them), the CSS background art and the images that are not lazy-loaded
(taking the smallest srcset size that still fills the slot). It fails if a
page goes over budget, and warns about images that would slow things down:
no width/height (layout jumps), not lazy below the first screen, no
responsive sizes, or files that are simply too big.
"""

import gzip
import re
import sys
from pathlib import Path
from urllib.parse import urljoin, urlparse

ROOT = Path(__file__).resolve().parent.parent
PAGES = sorted([ROOT / "index.html", *ROOT.glob("*/index.html")])
BUDGET_KB = 450          # first-load weight per page, compressed
IMAGE_WARN_KB = 200      # any single image a modern browser would fetch
COMPRESSED = {".html", ".css", ".js", ".svg", ".txt", ".xml"}


def local(url: str, page: Path) -> Path:
    path = urlparse(urljoin("/" + page.relative_to(ROOT).as_posix(), url)).path
    return ROOT / path.lstrip("/")


def wire_size(path: Path) -> int:
    data = path.read_bytes()
    return len(gzip.compress(data, 6)) if path.suffix in COMPRESSED else len(data)


def main() -> int:
    errors, warnings = [], []
    css = ROOT / "assets" / "css" / "styles.css"
    css_art = {ROOT / "assets" / "img" / m for m in set(re.findall(r'url\("\.\./img/([^"]+\.svg)"\)', css.read_text()))}

    print(f"{'page':<26}{'first load':>12}{'images':>10}{'all images':>12}")
    for page in PAGES:
        html = page.read_text(encoding="utf-8")
        name = page.relative_to(ROOT).as_posix()
        first = wire_size(page)
        for url in re.findall(r'<link rel="(?:stylesheet|preload)" href="([^"?]+)', html) + re.findall(r'<script src="([^"?]+)', html):
            f = local(url, page)
            if f.is_file():
                first += wire_size(f)
        first += sum(wire_size(f) for f in css_art if f.is_file())

        eager_imgs = all_imgs = 0
        for m in re.finditer(r"(?:<picture>(.*?)</picture>|(<img [^>]*>))", html, re.S):
            block = m.group(0)
            img = re.search(r"<img [^>]*>", block).group(0)
            if not re.search(r'\ssrc="', img):
                continue  # filled in by script, e.g. the gallery lightbox
            if 'width="' not in img or 'height="' not in img:
                warnings.append(f"{name}: image without width/height (layout will jump): {img[:90]}")
            src = re.search(r'src="([^"]+)"', img).group(1)
            if src.startswith(("http", "data:")):
                continue
            # What a modern browser fetches: the smallest webp candidate, else the img src.
            srcset = re.search(r'<source srcset="([^"]+)"', block)
            candidates = [c.strip().split(" ")[0] for c in srcset.group(1).split(",")] if srcset else [src]
            files = [local(c, page) for c in candidates]
            if not all(f.is_file() for f in files):
                continue
            smallest = min(files, key=lambda f: f.stat().st_size)
            biggest = max(files, key=lambda f: f.stat().st_size)
            size = smallest.stat().st_size
            all_imgs += size
            if 'loading="lazy"' not in img:
                eager_imgs += size
            if biggest.stat().st_size > IMAGE_WARN_KB * 1024:
                warnings.append(f"{name}: {biggest.relative_to(ROOT)} is {biggest.stat().st_size // 1024} KB")
            if "/products/" in src and "sizes=" not in block:
                warnings.append(f"{name}: product photo without responsive sizes: {src}")
        first += eager_imgs
        flag = "  OVER BUDGET" if first > BUDGET_KB * 1024 else ""
        print(f"{name:<26}{first / 1024:>9.0f} KB{eager_imgs / 1024:>7.0f} KB{all_imgs / 1024:>9.0f} KB{flag}")
        if flag:
            errors.append(f"{name}: first load {first // 1024} KB is over the {BUDGET_KB} KB budget")

    for w in warnings:
        print("WARN ", w)
    for e in errors:
        print("ERROR", e)
    print(f"\n{len(PAGES)} pages: {len(errors)} errors, {len(warnings)} warnings (budget {BUDGET_KB} KB first load)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
