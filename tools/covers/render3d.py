import os, sys
from playwright.sync_api import sync_playwright
from PIL import Image
from covers import COVERS
from lib import CHROME, HERE

OUT = os.path.join(HERE, "out")
D3 = OUT + "/3d"
os.makedirs(D3, exist_ok=True)
W, H, D = 400, 600, 58

def scene(slug, angle, tilt):
    f = f"file://{OUT}/{slug}-front.png"; b = f"file://{OUT}/{slug}-back.png"; s = f"file://{OUT}/{slug}-spine.png"
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;background:transparent}}
.stage{{width:760px;height:900px;display:grid;place-items:center;perspective:2400px;perspective-origin:50% 42%}}
.book{{position:relative;width:{W}px;height:{H}px;transform-style:preserve-3d;transform:translateY(-14px) rotateX({tilt}deg) rotateY({angle}deg)}}
.f{{position:absolute;top:0;left:0;width:{W}px;height:{H}px;background-size:100% 100%;border-radius:3px;backface-visibility:hidden;overflow:hidden}}
.front{{background-image:url('{f}');transform:translateZ({D/2}px)}}
.back{{background-image:url('{b}');transform:rotateY(180deg) translateZ({D/2}px)}}
.front::after{{content:"";position:absolute;inset:0;background:
 linear-gradient(90deg,rgba(0,0,0,.30) 0,rgba(0,0,0,0) 1.8%,rgba(255,255,255,.20) 3.4%,rgba(0,0,0,.14) 5%,rgba(0,0,0,0) 7.5%),
 linear-gradient(104deg,rgba(255,255,255,0) 30%,rgba(255,255,255,.22) 43%,rgba(255,255,255,.05) 50%,rgba(255,255,255,0) 60%),
 linear-gradient(90deg,rgba(0,0,0,.05),rgba(0,0,0,0) 35%,rgba(0,0,0,.07))}}
.back::after{{content:"";position:absolute;inset:0;background:
 linear-gradient(270deg,rgba(0,0,0,.30) 0,rgba(0,0,0,0) 1.8%,rgba(255,255,255,.20) 3.4%,rgba(0,0,0,.14) 5%,rgba(0,0,0,0) 7.5%),
 linear-gradient(76deg,rgba(255,255,255,0) 30%,rgba(255,255,255,.20) 43%,rgba(255,255,255,.05) 50%,rgba(255,255,255,0) 60%),
 linear-gradient(270deg,rgba(0,0,0,.05),rgba(0,0,0,0) 35%,rgba(0,0,0,.07))}}
.spine{{position:absolute;top:0;left:{(W-D)/2}px;width:{D}px;height:{H}px;background-image:url('{s}');background-size:100% 100%;transform:rotateY(-90deg) translateZ({W/2}px);border-radius:2px;overflow:hidden;backface-visibility:hidden}}
.spine::after{{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.42),rgba(0,0,0,.16) 30%,rgba(255,255,255,.10) 52%,rgba(0,0,0,.18) 72%,rgba(0,0,0,.40))}}
.fore{{position:absolute;top:5px;left:{(W-D)/2+3}px;width:{D-6}px;height:{H-10}px;transform:rotateY(90deg) translateZ({W/2-6}px);background:repeating-linear-gradient(90deg,#f1e8d6 0 1.5px,#d9cdb5 1.5px 2.5px);backface-visibility:hidden}}
.fore::after{{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.22),rgba(0,0,0,0) 30%,rgba(0,0,0,0) 70%,rgba(0,0,0,.22))}}
.top{{position:absolute;left:5px;top:{(H-D)/2+3}px;width:{W-11}px;height:{D-6}px;transform:rotateX(90deg) translateZ({H/2-5}px);background:repeating-linear-gradient(0deg,#f4ecdc 0 1.5px,#ddd1ba 1.5px 2.5px);backface-visibility:hidden}}
.shadow{{position:absolute;left:{-W*0.16}px;top:{(H-D*5)/2}px;width:{W*1.32}px;height:{D*5}px;transform:rotateX(90deg) translateZ({-H/2-2}px);background:radial-gradient(ellipse at center,rgba(20,12,6,.62) 0,rgba(20,12,6,.34) 34%,rgba(20,12,6,0) 70%);filter:blur(9px)}}
</style></head><body><div class="stage"><div class="book"><div class="shadow"></div><div class="f back"></div><div class="spine"></div><div class="fore"></div><div class="top"></div><div class="f front"></div></div></div></body></html>"""

def trim(im, pad=18):
    box = im.getchannel("A").point(lambda v: 255 if v > 6 else 0).getbbox()
    x0, y0, x1, y1 = box
    return im.crop((max(0, x0 - pad), max(0, y0 - pad), min(im.width, x1 + pad), min(im.height, y1 + pad)))

only = set(sys.argv[1:])
views = [("front", 31, -5), ("back", 149, -5), ("fore", -31, -5)]
with sync_playwright() as p:
    br = p.chromium.launch(executable_path=CHROME, args=["--no-sandbox", "--allow-file-access-from-files"])
    pg = br.new_page(viewport={"width": 760, "height": 900}, device_scale_factor=2)
    for c in COVERS:
        slug = c[0]
        if only and slug not in only: continue
        for name, ang, tilt in views:
            hp = f"{D3}/_{slug}-{name}.html"
            open(hp, "w").write(scene(slug, ang, tilt))
            pg.goto("file://" + hp)
            pg.wait_for_timeout(150)
            raw = f"{D3}/{slug}-{name}.png"
            pg.screenshot(path=raw, omit_background=True)
            im = trim(Image.open(raw).convert("RGBA"))
            im.save(raw)
        print("3d", slug, flush=True)
    br.close()
