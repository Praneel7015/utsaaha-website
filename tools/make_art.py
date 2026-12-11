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


TILE = 420
STITCH = ' stroke-dasharray="3.2 2.4" stroke-linecap="round"'  # kantha running stitch


def roundel(stitch=False):
    """Chakra medallion (a small mandala), as on the maroon motif kurti."""
    st = STITCH if stitch else ""
    g = [ring(0, 22, f' stroke-width="1.6"{st}'), ring(0, 18), ring(0, 9, ' stroke-width="1.4"')]
    g.append(dots(0, 13.5, 12, 1.4))
    g.append(spokes(0, 19, 22, 24))
    g.append(spokes(0, 3, 9, 8))
    g.append('<circle r="2.4" fill="currentColor" stroke="none"/>')
    return "".join(g)


def buta(stitch=False):
    """Paisley (buta) with a curled tip, as on the blue motif kurti."""
    st = STITCH if stitch else ""
    body = "M0 22 C-15 22 -21 8 -16 -4 C-11 -15 0 -16 5 -22 C8 -26 7 -31 3 -32 C9 -33 14 -28 13 -21 C12 -12 17 -6 16 4 C15 15 9 22 0 22 Z"
    inner = "M0 15 C-9 15 -13 7 -10 -1 C-7 -8 0 -9 4 -13 C8 -9 10 -4 10 3 C10 10 6 15 0 15 Z"
    return "".join([
        f'<path d="{body}" stroke-width="1.6"{st}/>',
        f'<path d="{inner}"/>',
        '<circle cx="0" cy="4" r="2.6" fill="currentColor" stroke="none"/>',
        '<circle cx="-5" cy="6" r="1" fill="currentColor" stroke="none"/>',
        '<circle cx="5" cy="6" r="1" fill="currentColor" stroke="none"/>',
        '<circle cx="0" cy="-2" r="1" fill="currentColor" stroke="none"/>',
        '<circle cx="0" cy="10" r="1" fill="currentColor" stroke="none"/>',
    ])


def ajrak_star(stitch=False):
    """Ajrak eight-point star: two squares turned 45 degrees, a ring and a seed."""
    st = STITCH if stitch else ""
    sq = "M-15 -15 L15 -15 L15 15 L-15 15 Z"
    return "".join([
        f'<path d="{sq}" stroke-width="1.5"{st}/>',
        f'<path d="{sq}" transform="rotate(45)" stroke-width="1.5"{st}/>',
        ring(0, 9),
        dots(0, 5, 8, 0.9),
        '<circle r="2" fill="currentColor" stroke="none"/>',
    ])


def bandhani(stitch=False):
    """Bandhani: tie-dye dots in two rings around a centre dot."""
    return dots(0, 7, 8, 1.6) + dots(0, 14, 14, 1.3, pi / 14) + '<circle r="2.2" fill="currentColor" stroke="none"/>'


def lozenge(stitch=False):
    """A single ikat lozenge with a stepped inner diamond and dots at the tips."""
    st = STITCH if stitch else ""
    return "".join([
        f'<path d="M0 -24 L14 0 L0 24 L-14 0 Z" stroke-width="1.5"{st}/>',
        '<path d="M0 -14 L4 -10 L8 0 L4 10 L0 14 L-4 10 L-8 0 L-4 -10 Z"/>',
        '<circle r="2.2" fill="currentColor" stroke="none"/>',
        '<circle cy="-29" r="1.4" fill="currentColor" stroke="none"/><circle cy="29" r="1.4" fill="currentColor" stroke="none"/>',
    ])


def scatter_tile(color, opacity, mix, seed):
    """A 420px repeat that reads like hand block printing, not wallpaper:
    about ten motifs from Utsaaha's garments (no flowers), scattered with
    varied size and angle, some worked as running stitch. Spacing is checked
    across the tile edges and motifs that cross an edge are drawn again on the
    far side, so the repeat is seamless."""
    import random
    rnd = random.Random(seed)
    t, gap = TILE, 112
    pts = []
    for _ in range(4000):
        if len(pts) >= 11:
            break
        x, y = rnd.uniform(0, t), rnd.uniform(0, t)
        if all(min(abs(x - a), t - abs(x - a)) ** 2 + min(abs(y - b), t - abs(y - b)) ** 2 >= gap * gap for a, b in pts):
            pts.append((x, y))
    out = []
    for i, (x, y) in enumerate(pts):
        motif = mix[i % len(mix)]
        size = rnd.uniform(0.75, 1.15)
        angle = rnd.uniform(-25, 25) if motif in (buta, lozenge) else rnd.uniform(0, 45)
        if motif in (lozenge, ajrak_star):
            angle = 0  # diamonds and the Ajrak star sit straight
        body = motif(stitch=rnd.random() < 0.4)
        for dx in (-t, 0, t):
            for dy in (-t, 0, t):
                if -40 < x + dx < t + 40 and -40 < y + dy < t + 40:
                    out.append(f'<g transform="translate({x + dx:.1f} {y + dy:.1f}) rotate({angle:.0f}) scale({size:.2f})">{body}</g>')
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{t}" height="{t}" viewBox="0 0 {t} {t}" fill="none" '
        f'stroke="{color}" stroke-width="1" color="{color}" opacity="{opacity}">{"".join(out)}</svg>\n'
    )


# The paisley (buta) was taken out at the client's request (Dec 2026); the
# function stays in case they want it back.
MIX_A = [roundel, ajrak_star, bandhani, roundel, lozenge, ajrak_star]
MIX_B = [lozenge, bandhani, ajrak_star, roundel, lozenge, bandhani]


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
        # Background prints: two scattered mixes that alternate between sections.
        IMG / "tile-light.svg": scatter_tile(MAROON, 0.09, MIX_A, 7),
        IMG / "tile-light-alt.svg": scatter_tile(MAROON, 0.09, MIX_B, 11),
        IMG / "tile-dark.svg": scatter_tile(GOLD, 0.13, MIX_A, 7),
        IMG / "tile-dark-alt.svg": scatter_tile(GOLD, 0.13, MIX_B, 11),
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
