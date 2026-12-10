"""Generate Utsaaha Lifestyle's decorative SVG artwork: mandalas, background tiles,
logo mark and placeholder photos.

Drawn in code so every piece stays crisp, tiny and easy to recolour.
Run from the project root:  python3 tools/make_art.py
"""

from html import escape
from math import cos, pi, sin
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "assets" / "img"

MAROON = "#7A1631"
MAROON_DARK = "#4E0B1F"
MAGENTA = "#B0186A"
GOLD = "#D4A24C"
ROSE = "#F3C6D9"
IVORY = "#FDF7F0"


def pt(c, r, a):
    return f"{c + cos(a) * r:.1f} {c + sin(a) * r:.1f}"


def petals(c, inner, outer, count, offset=0.0, round_tip=False, width=1.0):
    """A ring of petals between two radii; pointed by default, rounded on request."""
    d = []
    w = pi / count * width
    for i in range(count):
        a = i / count * 2 * pi + offset
        if round_tip:
            mid = inner + (outer - inner) * 0.55
            d.append(
                f"M{pt(c, inner, a - w)} C{pt(c, mid, a - w * 1.1)} {pt(c, outer, a - w * 0.55)} {pt(c, outer, a)} "
                f"C{pt(c, outer, a + w * 0.55)} {pt(c, mid, a + w * 1.1)} {pt(c, inner, a + w)}"
            )
        else:
            d.append(f"M{pt(c, inner, a - w)} Q{pt(c, outer * 1.04, a)} {pt(c, inner, a + w)}")
    return f'<path d="{" ".join(d)}"/>'


def spokes(c, inner, outer, count, offset=0.0):
    d = " ".join(
        f"M{pt(c, inner, i / count * 2 * pi + offset)} L{pt(c, outer, i / count * 2 * pi + offset)}" for i in range(count)
    )
    return f'<path d="{d}"/>'


def scallops(c, r, count):
    """Outward half-circle bumps around a circle, like a temple-cloth border."""
    chord = 2 * r * sin(pi / count)
    rr = chord / 2
    d = [f"M{pt(c, r, 0)}"]
    for i in range(1, count + 1):
        d.append(f"A{rr:.1f} {rr:.1f} 0 0 0 {pt(c, r, i / count * 2 * pi)}")
    return f'<path d="{" ".join(d)}"/>'


def dots(c, r, count, size, offset=0.0):
    return "".join(
        f'<circle cx="{c + cos(i / count * 2 * pi + offset) * r:.1f}" cy="{c + sin(i / count * 2 * pi + offset) * r:.1f}" r="{size}" fill="currentColor" stroke="none"/>'
        for i in range(count)
    )


def ring(c, r, extra=""):
    return f'<circle cx="{c}" cy="{c}" r="{r}"{extra}/>'


def mandala_body(c=200):
    """The full lotus mandala on a 400×400 canvas."""
    return "".join(
        [
            ring(c, 197),
            ring(c, 191, ' stroke-dasharray="0.1 5.5" stroke-linecap="round" stroke-width="2"'),
            scallops(c, 178, 48),
            ring(c, 178),
            petals(c, 128, 174, 24, round_tip=True, width=0.8),
            petals(c, 128, 160, 24, offset=pi / 24, width=0.6),
            dots(c, 166, 24, 1.6, offset=pi / 24),
            ring(c, 128),
            ring(c, 121, ' stroke-dasharray="2 5"'),
            petals(c, 80, 118, 16, round_tip=True, width=0.85),
            petals(c, 80, 106, 16, offset=pi / 16, width=0.55),
            spokes(c, 80, 96, 32, offset=pi / 32),
            ring(c, 80),
            dots(c, 73, 32, 1.3),
            ring(c, 66),
            petals(c, 38, 64, 12, round_tip=True),
            petals(c, 38, 56, 12, offset=pi / 12, width=0.5),
            ring(c, 38),
            petals(c, 14, 36, 8, round_tip=True),
            ring(c, 12),
            f'<circle cx="{c}" cy="{c}" r="4" fill="currentColor" stroke="none"/>',
        ]
    )


def mandala_svg(color, stroke=0.9):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 400" fill="none" '
        f'stroke="{color}" stroke-width="{stroke}" color="{color}">{mandala_body()}</svg>\n'
    )


TILE = 160


def tile_svg(color, opacity):
    """A 160px block-print repeat taken from the prints on Utsaaha's own garments
    (no flowers): an ikat-style diamond lattice, a chakra roundel like the maroon
    motif kurti in each diamond, a paisley buta like the blue motif kurti in the
    alternate diamond, and Bandhani dot clusters on the lattice."""
    t, h = TILE, TILE // 2

    # Ikat lattice: each diamond edge drawn as a double line, overshooting the
    # tile a little so neighbouring tiles join without a seam.
    e = 6
    lattice = []
    for off in (-2.5, 2.5):
        lattice.append(
            f'<path d="M{-e} {h + e + off} L{h + e} {-e + off} '  # x + y = h
            f'M{h - e} {t + e + off} L{t + e} {h - e + off} '  # x + y = 3h
            f'M{-e} {h - e + off} L{h + e} {t + e + off} '  # y - x = h
            f'M{h - e} {-e + off} L{t + e} {h + e + off}"/>'  # x - y = h
        )

    def roundel(cx, cy):
        """Chakra medallion: rings, a dotted band and short spokes, as block-printed."""
        g = [ring(0, 22, ' stroke-width="1.6"'), ring(0, 18), ring(0, 9, ' stroke-width="1.4"')]
        g.append(dots(0, 13.5, 12, 1.4))
        g.append(spokes(0, 19, 22, 24))
        g.append(spokes(0, 3, 9, 8))
        g.append('<circle r="2.4" fill="currentColor" stroke="none"/>')
        return f'<g transform="translate({cx} {cy})">{"".join(g)}</g>'

    def buta(cx, cy):
        """Paisley (buta): teardrop body with a curled tip, an inner outline and a seed."""
        body = "M0 22 C-15 22 -21 8 -16 -4 C-11 -15 0 -16 5 -22 C8 -26 7 -31 3 -32 C9 -33 14 -28 13 -21 C12 -12 17 -6 16 4 C15 15 9 22 0 22 Z"
        inner = "M0 15 C-9 15 -13 7 -10 -1 C-7 -8 0 -9 4 -13 C8 -9 10 -4 10 3 C10 10 6 15 0 15 Z"
        g = [
            f'<path d="{body}" stroke-width="1.6"/>',
            f'<path d="{inner}"/>',
            '<circle cx="0" cy="4" r="2.6" fill="currentColor" stroke="none"/>',
            '<circle cx="-5" cy="6" r="1" fill="currentColor" stroke="none"/>',
            '<circle cx="5" cy="6" r="1" fill="currentColor" stroke="none"/>',
            '<circle cx="0" cy="-2" r="1" fill="currentColor" stroke="none"/>',
            '<circle cx="0" cy="10" r="1" fill="currentColor" stroke="none"/>',
        ]
        return f'<g transform="translate({cx} {cy}) rotate(-12) scale(0.9)">{"".join(g)}</g>'

    def bandhani(cx, cy):
        return "".join(
            f'<circle cx="{cx + dx}" cy="{cy + dy}" r="1.5" fill="currentColor" stroke="none"/>'
            for dx, dy in ((0, -4), (4, 0), (0, 4), (-4, 0))
        )

    butas = "".join(buta(x, y) for x in (0, t) for y in (0, t))
    knots = "".join(bandhani(x, y) for x, y in ((h / 2, h / 2), (t - h / 2, h / 2), (h / 2, t - h / 2), (t - h / 2, t - h / 2)))
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{t}" height="{t}" viewBox="0 0 {t} {t}" fill="none" '
        f'stroke="{color}" stroke-width="1" color="{color}" opacity="{opacity}">'
        f'{"".join(lattice)}{roundel(h, h)}{butas}{knots}</svg>\n'
    )


def logo_mark_svg():
    """Small solid mandala used beside the wordmark and as the favicon."""
    c = 32
    outer = petals(c, 14, 30, 8, round_tip=True)
    inner = petals(c, 9, 22, 8, offset=pi / 8, round_tip=True, width=0.8)
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">'
        f'<g fill="{MAROON}" stroke="none">{outer}</g>'
        f'<g fill="{MAGENTA}" stroke="{IVORY}" stroke-width="1">{inner}</g>'
        f'<circle cx="{c}" cy="{c}" r="9" fill="{IVORY}"/>'
        f'<circle cx="{c}" cy="{c}" r="5.5" fill="{GOLD}"/>'
        "</svg>\n"
    )


def placeholder_svg(label, w, h, tone):
    """A clearly-marked stand-in photo: brand gradient, faint mandala, label."""
    a, b = tone
    label = escape(label)
    size = min(w, h) * 1.15
    scale = size / 400
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{label} (placeholder)">'
        f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient></defs>'
        f'<rect width="{w}" height="{h}" fill="url(#g)"/>'
        f'<g transform="translate({(w - size) / 2:.0f} {(h - size) / 2:.0f}) scale({scale:.3f})" fill="none" stroke="{ROSE}" '
        f'stroke-width="1.1" color="{ROSE}" opacity="0.35">{mandala_body()}</g>'
        f'<g font-family="Georgia, serif" text-anchor="middle" fill="{IVORY}">'
        f'<text x="{w / 2}" y="{h - 72}" font-size="{w * 0.052:.0f}">{label}</text>'
        f'<text x="{w / 2}" y="{h - 38}" font-size="{w * 0.026:.0f}" letter-spacing="3" opacity="0.75">PHOTO COMING SOON</text>'
        "</g></svg>\n"
    )


def og_svg():
    """1200×630 social-share card; rendered to PNG by tools/make_icons.sh."""
    w, h = 1200, 630
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
        f'<defs><radialGradient id="glow" cx="0.85" cy="0.1" r="0.8"><stop offset="0" stop-color="{MAGENTA}" stop-opacity="0.55"/>'
        f'<stop offset="1" stop-color="{MAROON_DARK}" stop-opacity="0"/></radialGradient></defs>'
        f'<rect width="{w}" height="{h}" fill="{MAROON_DARK}"/><rect width="{w}" height="{h}" fill="url(#glow)"/>'
        f'<g transform="translate(700 -40) scale(1.75)" fill="none" stroke="{GOLD}" stroke-width="0.9" color="{GOLD}" opacity="0.35">{mandala_body()}</g>'
        f'<text x="90" y="300" font-family="Samarkan" font-size="150" fill="{IVORY}">Utsaaha</text>'
        f'<text x="98" y="372" font-family="Georgia, serif" font-size="34" letter-spacing="12" fill="{GOLD}">LIFESTYLE</text>'
        f'<text x="94" y="440" font-family="Georgia, serif" font-size="40" fill="{ROSE}">Handmade with heart. Bought with purpose.</text>'
        f'<text x="94" y="500" font-family="Georgia, serif" font-size="28" fill="{IVORY}" opacity="0.8">Every purchase helps two children learn.</text>'
        "</svg>\n"
    )


PLACEHOLDERS = {
    # name: (label, width, height, gradient)
    "hero": ("Utsaaha women at work", 800, 1000, (MAROON, MAGENTA)),
    "in-house": ("Our in-house unit", 800, 1000, (MAGENTA, MAROON)),
    "home-artisans": ("Home-based artisans", 800, 1000, (MAROON, "#A3502A")),
    "women": ("Women's kurtis", 800, 1000, (MAGENTA, MAROON)),
    "men": ("Men's kurtas", 800, 1000, (MAROON, MAROON_DARK)),
    "kids": ("Kids' kurtas, frocks & lehengas", 800, 1000, ("#C2437F", MAROON)),
    "pets": ("Jackets for cats & dogs", 800, 1000, (MAROON_DARK, MAGENTA)),
    "jewellery": ("Handmade jewellery", 800, 1000, (MAGENTA, "#A3502A")),
    "crafts": ("Arts & crafts", 800, 1000, (MAROON, "#A3502A")),
    "decor": ("Handmade decor", 800, 1000, ("#A3502A", MAROON)),
    "unit": ("Women at our unit", 1200, 800, (MAROON, MAGENTA)),
    "artisan-home": ("An artisan at home", 1200, 800, (MAROON, "#A3502A")),
    "fabric": ("Sustainable cotton & heritage prints", 1200, 800, (MAROON_DARK, MAGENTA)),
    "children": ("Children learning through Sankalp", 1200, 800, (MAGENTA, MAROON_DARK)),
    "exhibition": ("Utsaaha exhibition", 1200, 800, (MAROON_DARK, MAGENTA)),
    "season": ("This season's print", 1200, 800, (MAGENTA, MAROON)),
    "kurti": ("Kurti", 800, 800, (MAGENTA, MAROON)),
    "kurta": ("Kurta", 800, 800, (MAROON, MAROON_DARK)),
    "boys-kurta": ("Boys' kurta", 800, 800, (MAROON, "#C2437F")),
    "frock": ("Frock", 800, 800, ("#C2437F", MAROON)),
    "lehenga": ("Lehenga", 800, 800, (MAGENTA, "#C2437F")),
    "pet-jacket": ("Pet jacket", 800, 800, (MAROON_DARK, MAGENTA)),
    "jewellery-sq": ("Jewellery", 800, 800, (MAGENTA, "#A3502A")),
    "craft-sq": ("Craft piece", 800, 800, (MAROON, "#A3502A")),
    "decor-sq": ("Decor piece", 800, 800, ("#A3502A", MAROON)),
}


def main():
    files = {
        # Page mandalas are CC0 artwork (assets/img/mandala-ornate.svg, mandala-lotus.svg); see CREDITS.md.
        IMG / "tile-light.svg": tile_svg(MAROON, 0.13),
        IMG / "tile-dark.svg": tile_svg(GOLD, 0.18),
        IMG / "logo-mark.svg": logo_mark_svg(),
        ROOT / "favicon.svg": logo_mark_svg(),
        ROOT / "tools" / "og-image.svg": og_svg(),
    }
    for name, (label, w, h, tone) in PLACEHOLDERS.items():
        files[IMG / "placeholders" / f"{name}.svg"] = placeholder_svg(label, w, h, tone)

    for path, svg in files.items():
        path.write_text(svg, encoding="utf-8")
        print(f"{path.relative_to(ROOT)}  {len(svg) / 1024:.1f} KB")


if __name__ == "__main__":
    main()
