"""Make the branded app QR codes: maroon, with the Utsaaha flower in the middle.

    python3 tools/make_qr.py

Writes assets/img/qr/<name>.svg (used on the site) and a 1200px .png of each
(for print: posters, stall standees, visiting cards). Needs `qrencode`.

The codes point straight at the Play Store pages, not through a short-link
service, so they keep working as long as the app listing does. Error
correction is level H (30%), which is what lets the flower cover the centre;
after writing, the PNGs are scanned with `zbarimg` (if installed) to make sure
they still read.
"""

import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "img" / "qr"
CODES = {
    "customer-app": "https://play.google.com/store/apps/details?id=com.utsaahalifestyle.customer",
    "seller-app": "https://play.google.com/store/apps/details?id=com.utsaahalifestyle.seller",
}
INK = "#7a1631"      # maroon modules
EYE = "#c01652"      # magenta centre of the corner markers
QUIET = 4            # modules of white margin, as the QR standard asks
LOGO_SHARE = 0.22    # flower disc diameter as a share of the code's width


def matrix(text: str) -> list[list[bool]]:
    out = subprocess.run(["qrencode", "-l", "H", "-m", "0", "-t", "ASCII", "-o", "-", text],
                         check=True, capture_output=True, text=True).stdout
    return [[line[i:i + 2] == "##" for i in range(0, len(line), 2)] for line in out.splitlines() if line]


def flower() -> str:
    """The logo mark's shapes, without its outer <svg> tag."""
    svg = (ROOT / "assets" / "img" / "logo-mark.svg").read_text(encoding="utf-8")
    return re.sub(r"^<svg[^>]*>|</svg>\s*$", "", svg.strip())


def build(text: str) -> str:
    m = matrix(text)
    n = len(m)
    size = n + 2 * QUIET
    c = size / 2
    r_logo = size * LOGO_SHARE / 2
    clear = r_logo + 0.6  # leave a ring of white around the flower

    def in_eye(x, y):
        return any(ex <= x < ex + 7 and ey <= y < ey + 7 for ex, ey in ((0, 0), (n - 7, 0), (0, n - 7)))

    dots = []
    for y, row in enumerate(m):
        for x, dark in enumerate(row):
            if not dark or in_eye(x, y):
                continue
            cx, cy = x + QUIET + 0.5, y + QUIET + 0.5
            if (cx - c) ** 2 + (cy - c) ** 2 < clear ** 2:
                continue
            dots.append(f'<rect x="{x + QUIET + 0.06:.2f}" y="{y + QUIET + 0.06:.2f}" width="0.88" height="0.88" rx="0.3"/>')

    eyes = []
    for ex, ey in ((0, 0), (n - 7, 0), (0, n - 7)):
        x, y = ex + QUIET, ey + QUIET
        eyes.append(
            f'<rect x="{x + 0.5}" y="{y + 0.5}" width="6" height="6" rx="1.6" fill="none" stroke="{INK}" stroke-width="1"/>'
            f'<rect x="{x + 2}" y="{y + 2}" width="3" height="3" rx="0.9" fill="{EYE}"/>'
        )

    scale = (2 * r_logo * 0.82) / 64
    logo = (f'<circle cx="{c}" cy="{c}" r="{r_logo:.2f}" fill="#fff"/>'
            f'<g transform="translate({c - 32 * scale:.3f} {c - 32 * scale:.3f}) scale({scale:.4f})">{flower()}</g>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" shape-rendering="geometricPrecision">'
            f'<rect width="{size}" height="{size}" rx="2" fill="#fff"/>'
            f'<g fill="{INK}">{"".join(dots)}</g>{"".join(eyes)}{logo}</svg>\n')


def main() -> int:
    if not shutil.which("qrencode"):
        sys.exit("qrencode is not installed")
    OUT.mkdir(parents=True, exist_ok=True)
    failed = []
    for name, url in CODES.items():
        svg_path, png_path = OUT / f"{name}.svg", OUT / f"{name}.png"
        svg_path.write_text(build(url), encoding="utf-8")
        subprocess.run(["magick", "-density", "1200", "-background", "white", str(svg_path),
                        "-resize", "1200x1200", "-strip", "-depth", "8", "-colors", "48", f"PNG8:{png_path}"], check=True)
        if shutil.which("zbarimg"):
            for px in (1200, 300, 160):
                read = subprocess.run(f"magick {png_path} -resize {px}x{px} png:- | zbarimg -q --raw -",
                                      shell=True, capture_output=True, text=True).stdout.strip()
                if read != url:
                    failed.append(f"{name} at {px}px read {read!r}")
        print(f"{svg_path.relative_to(ROOT)}  {svg_path.stat().st_size // 1024} KB  -> {url}")
    for f in failed:
        print("SCAN FAILED:", f)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
