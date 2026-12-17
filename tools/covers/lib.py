"""Small SVG drawing toolkit for the Books Worldwide sample cover set."""
import math
import os
from html import escape

HERE = os.path.dirname(os.path.abspath(__file__))
FONTDIR = os.path.join(HERE, "node_modules", "@fontsource")
CHROME = os.environ.get("CHROME", "/usr/bin/google-chrome")

FONT_FILES = {
    "Playfair Display": ("playfair-display", [(400, "normal"), (700, "normal"), (900, "normal"), (400, "italic"), (700, "italic")]),
    "Abril Fatface": ("abril-fatface", [(400, "normal")]),
    "Cormorant Garamond": ("cormorant-garamond", [(500, "normal"), (600, "normal"), (700, "normal"), (500, "italic"), (600, "italic")]),
    "IM Fell English": ("im-fell-english", [(400, "normal"), (400, "italic")]),
    "IM Fell English SC": ("im-fell-english-sc", [(400, "normal")]),
    "Cinzel": ("cinzel", [(400, "normal"), (700, "normal")]),
    "Josefin Sans": ("josefin-sans", [(400, "normal"), (600, "normal"), (700, "normal")]),
    "Bebas Neue": ("bebas-neue", [(400, "normal")]),
    "Oswald": ("oswald", [(400, "normal"), (600, "normal")]),
    "Limelight": ("limelight", [(400, "normal")]),
    "Fredoka": ("fredoka", [(500, "normal"), (700, "normal")]),
    "DM Serif Display": ("dm-serif-display", [(400, "normal"), (400, "italic")]),
    "Libre Caslon Display": ("libre-caslon-display", [(400, "normal")]),
    "Alfa Slab One": ("alfa-slab-one", [(400, "normal")]),
    "Sacramento": ("sacramento", [(400, "normal")]),
    "Special Elite": ("special-elite", [(400, "normal")]),
    "Fraunces": ("fraunces", [(400, "normal"), (600, "normal"), (800, "normal"), (400, "italic"), (600, "italic")]),
}


def font_css():
    out = []
    for family, (pkg, variants) in FONT_FILES.items():
        for weight, style in variants:
            out.append(
                f"@font-face{{font-family:'{family}';font-weight:{weight};font-style:{style};"
                f"src:url('file://{FONTDIR}/{pkg}/files/{pkg}-latin-{weight}-{style}.woff2') format('woff2');}}"
            )
    return "\n".join(out)


# Palette drawn from the site's own variables plus close vintage neighbours.
INK = "#1d1b1a"; PAPER = "#f6f0e5"; CREAM = "#fffaf1"; DEEP = "#e7dccb"
RED = "#c54432"; REDD = "#8d2d24"; BLUE = "#2854a4"; GREEN = "#315943"; GOLD = "#d9aa43"
TEAL = "#3f7f86"; SKY = "#8fbac3"; CORAL = "#df7058"; NAVY = "#1e2c4a"; OLIVE = "#6f6a3a"
BLUSH = "#ecc3b2"; PLUM = "#4f2a40"; SAND = "#e3cfa6"; RUST = "#a9502c"; COPPER = "#b8692f"
MIDNIGHT = "#141c2e"; SAFFRON = "#e9a83a"; MOSS = "#55703f"; DUSK = "#213a63"


def _a(k):
    return " ".join(f'{key.replace("_", "-")}="{val}"' for key, val in k.items() if val is not None)


def circ(cx, cy, r, fill="none", **k):
    return f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{fill}" {_a(k)}/>'


def ell(cx, cy, rx, ry, fill="none", **k):
    return f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{fill}" {_a(k)}/>'


def rect(x, y, w, h, fill="none", **k):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" fill="{fill}" {_a(k)}/>'


def poly(pts, fill="none", **k):
    p = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return f'<polygon points="{p}" fill="{fill}" {_a(k)}/>'


def path(d, fill="none", **k):
    return f'<path d="{d}" fill="{fill}" {_a(k)}/>'


def line(x1, y1, x2, y2, stroke=INK, sw=2, **k):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{stroke}" stroke-width="{sw}" {_a(k)}/>'


def g(body, **k):
    return f"<g {_a(k)}>{body}</g>"


def text(x, y, s, size, font, fill=INK, anchor="middle", ls=0, weight=400, style="normal", **k):
    return (
        f'<text x="{x}" y="{y}" font-family="\'{font}\'" font-size="{size}" fill="{fill}" text-anchor="{anchor}" '
        f'letter-spacing="{ls}" font-weight="{weight}" font-style="{style}" {_a(k)}>{escape(s)}</text>'
    )


def lines(x, y, arr, size, font, lh=1.06, **k):
    return "".join(text(x, y + i * size * lh, s, size, font, **k) for i, s in enumerate(arr))


def wave(y, amp, wl, phase=0.0, bottom=1200, x0=-20, x1=820, step=10):
    pts = []
    x = x0
    while x <= x1:
        pts.append((x, y + amp * math.sin((x / wl) * 2 * math.pi + phase)))
        x += step
    d = "M" + " L".join(f"{px:.1f},{py:.1f}" for px, py in pts) + f" L{x1},{bottom} L{x0},{bottom} Z"
    return d


def star(cx, cy, r, fill, points=5, inner=0.42, rot=-90, **k):
    pts = []
    for i in range(points * 2):
        rr = r if i % 2 == 0 else r * inner
        a = math.radians(rot + i * 180 / points)
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return poly(pts, fill, **k)


def rays(cx, cy, r0, r1, n, fill, spread=360, start=0, duty=0.5, **k):
    out = []
    step = spread / n
    for i in range(n):
        a0 = math.radians(start + i * step)
        a1 = math.radians(start + i * step + step * duty)
        out.append(poly([
            (cx + r0 * math.cos(a0), cy + r0 * math.sin(a0)), (cx + r1 * math.cos(a0), cy + r1 * math.sin(a0)),
            (cx + r1 * math.cos(a1), cy + r1 * math.sin(a1)), (cx + r0 * math.cos(a1), cy + r0 * math.sin(a1)),
        ], fill, **k))
    return "".join(out)


def frame(inset, stroke, sw=3, gap=12, w=800, h=1200):
    return (
        rect(inset, inset, w - 2 * inset, h - 2 * inset, "none", stroke=stroke, stroke_width=sw)
        + rect(inset + gap, inset + gap, w - 2 * (inset + gap), h - 2 * (inset + gap), "none", stroke=stroke, stroke_width=max(1, sw / 2.5))
    )


def rule(cx, y, half, stroke, sw=2, dot=True):
    out = line(cx - half, y, cx + half, y, stroke, sw)
    if dot:
        out += poly([(cx, y - 7), (cx + 7, y), (cx, y + 7), (cx - 7, y)], stroke)
    return out


def wrap(body, seed, bg, w=800, h=1200, rough=True):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">
<defs>
<filter id="rough" x="-4%" y="-4%" width="108%" height="108%"><feTurbulence type="fractalNoise" baseFrequency="0.018" numOctaves="2" seed="{seed}" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="7" xChannelSelector="R" yChannelSelector="G"/></filter>
<filter id="ink" x="-2%" y="-2%" width="104%" height="104%"><feTurbulence type="fractalNoise" baseFrequency="0.09" numOctaves="2" seed="{seed + 3}" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="2.2" xChannelSelector="R" yChannelSelector="G"/></filter>
<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="3" seed="{seed + 7}"/><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="linear" slope="0" intercept="1"/></feComponentTransfer></filter>
<filter id="mottle" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.006" numOctaves="3" seed="{seed + 11}"/><feColorMatrix type="saturate" values="0"/><feComponentTransfer><feFuncA type="linear" slope="0" intercept="1"/></feComponentTransfer></filter>
<radialGradient id="vig" cx="50%" cy="50%" r="78%"><stop offset="55%" stop-color="#000" stop-opacity="0"/><stop offset="100%" stop-color="#2a1a0c" stop-opacity=".26"/></radialGradient>
</defs>
<rect width="{w}" height="{h}" fill="{bg}"/>
{body}
<rect width="{w}" height="{h}" filter="url(#mottle)" opacity=".10" style="mix-blend-mode:multiply"/>
<rect width="{w}" height="{h}" filter="url(#grain)" opacity=".20" style="mix-blend-mode:multiply"/>
<rect width="{w}" height="{h}" filter="url(#grain)" opacity=".06" style="mix-blend-mode:screen"/>
<rect width="{w}" height="{h}" fill="url(#vig)"/>
</svg>'''
