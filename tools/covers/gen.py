import os, sys
from html import escape
from playwright.sync_api import sync_playwright
from PIL import Image
from lib import *
from covers import COVERS

OUT = os.path.join(HERE, "out")
os.makedirs(OUT, exist_ok=True)
CSS = font_css()

def fo(x, y, w, h, html, style):
    return f'<foreignObject x="{x}" y="{y}" width="{w}" height="{h}"><div xmlns="http://www.w3.org/1999/xhtml" style="{style}">{escape(html)}</div></foreignObject>'

def back_svg(c, seed):
    slug, title, cat, fmt, fn, sbg, sfg, bbg, bfg, bacc, tag, blurb = c
    b = frame(40, bfg, 3, 12)
    b += rule(400, 196, 90, bacc)
    b += fo(110, 244, 580, 300, tag, f"font-family:'Playfair Display';font-style:italic;font-weight:700;font-size:54px;line-height:1.14;color:{bfg};text-align:center")
    b += fo(140, 590, 520, 330, blurb, f"font-family:'Cormorant Garamond';font-weight:600;font-size:35px;line-height:1.36;color:{bfg};text-align:center")
    b += rule(400, 968, 60, bacc, dot=False)
    b += text(400, 1024, cat.upper(), 24, "Josefin Sans", fill=bacc, ls=9, weight=700)
    b += text(400, 1080, title.upper(), 19, "Josefin Sans", fill=bfg, ls=5, weight=600, opacity=".85")
    return wrap(b, seed + 100, bbg)

def spine_svg(c, seed):
    slug, title, cat, fmt, fn, sbg, sfg, bbg, bfg, bacc, tag, blurb = c
    b = line(14, 40, 96, 40, sfg, 2) + line(14, 1160, 96, 1160, sfg, 2)
    b += poly([(55, 62), (65, 76), (55, 90), (45, 76)], sfg) + poly([(55, 1110), (65, 1124), (55, 1138), (45, 1124)], sfg)
    size = 30 if len(title) <= 26 else 26
    b += f'<text transform="translate(55,600) rotate(90)" text-anchor="middle" dominant-baseline="central" font-family="\'Josefin Sans\'" font-weight="700" font-size="{size}" letter-spacing="5" fill="{sfg}">{escape(title.upper())}</text>'
    return wrap(b, seed + 200, sbg, w=110, h=1200)

def page_html(svg, w, h):
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS} html,body{{margin:0;padding:0;background:#fff}} svg{{display:block}}</style></head><body>{svg}</body></html>"

only = set(sys.argv[1:])
with sync_playwright() as p:
    br = p.chromium.launch(executable_path=CHROME, args=["--no-sandbox", "--allow-file-access-from-files"])
    pg = br.new_page(viewport={"width": 800, "height": 1200})
    for i, c in enumerate(COVERS):
        slug = c[0]
        if only and slug not in only: continue
        bg, body = c[4]()
        jobs = [("front", wrap(body, i * 13 + 5, bg), 800), ("back", back_svg(c, i * 13 + 5), 800), ("spine", spine_svg(c, i * 13 + 5), 110)]
        for kind, svg, w in jobs:
            path_html = f"{OUT}/_{slug}-{kind}.html"
            open(path_html, "w").write(page_html(svg, w, 1200))
            pg.set_viewport_size({"width": w, "height": 1200})
            pg.goto("file://" + path_html)
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(120)
            pg.screenshot(path=f"{OUT}/{slug}-{kind}.png", clip={"x": 0, "y": 0, "width": w, "height": 1200})
        print("ok", slug, flush=True)
    br.close()

def sheet(kind, name, cols=8):
    files = [f"{OUT}/{c[0]}-{kind}.png" for c in COVERS]
    tw, th = (240, 360)
    rows = (len(files) + cols - 1) // cols
    im = Image.new("RGB", (cols * (tw + 12) + 12, rows * (th + 12) + 12), "#8a8a8a")
    for k, f in enumerate(files):
        t = Image.open(f).convert("RGB").resize((tw, th), Image.LANCZOS)
        im.paste(t, (12 + (k % cols) * (tw + 12), 12 + (k // cols) * (th + 12)))
    im.save(f"{OUT}/{name}.jpg", quality=88)
sheet("front", "sheet-front"); sheet("back", "sheet-back")
print("sheets done")
