"""Writes the web-ready cover files into public/covers."""
import os
from PIL import Image
from covers import COVERS
from lib import HERE

OUT = os.path.join(HERE, "out")
PUBLIC = os.path.normpath(os.path.join(HERE, "..", "..", "public", "covers"))
os.makedirs(os.path.join(PUBLIC, "3d"), exist_ok=True)
for cover in COVERS:
    slug = cover[0]
    for kind, name in (("front", slug), ("back", slug + "-back")):
        image = Image.open(f"{OUT}/{slug}-{kind}.png").convert("RGB").resize((480, 720), Image.LANCZOS)
        image.save(f"{PUBLIC}/{name}.webp", "WEBP", quality=84, method=6)
    for view in ("front", "back", "fore"):
        image = Image.open(f"{OUT}/3d/{slug}-{view}.png").convert("RGBA")
        ratio = 900 / image.height
        image = image.resize((round(image.width * ratio), 900), Image.LANCZOS)
        image.save(f"{PUBLIC}/3d/{slug}-{view}.webp", "WEBP", quality=86, method=6)
print("covers written to", PUBLIC)
