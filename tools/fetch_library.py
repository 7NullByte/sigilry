"""Pixelate every theSVG logo whose license allows it into forge/library.json.
Run: python tools/fetch_library.py PATH/TO/thesvg   (needs cairosvg and pillow)"""
import io, json, sys
from multiprocessing import Pool
from pathlib import Path
import cairosvg
from PIL import Image

SRC = Path(sys.argv[1])
ALLOWED = ("CC0", "MIT", "Apache", "CC-BY-4", "CC-BY-SA", "brand-use", "Trademark", "Fair Use")

def pixelate(item):
    path = SRC / "public" / "icons" / item["slug"] / "default.svg"
    try:
        if path.stat().st_size > 60000:
            return None
        png = cairosvg.svg2png(bytestring=path.read_bytes(), output_width=96, output_height=96)
        big = Image.open(io.BytesIO(png)).convert("RGBA")
        big = big.crop(big.getbbox())
        big.thumbnail((16, 16), Image.BOX)
    except Exception:
        return None
    canvas = Image.new("RGBA", (16, 16))
    canvas.paste(big, ((16 - big.width) // 2, (16 - big.height) // 2))
    cells = "".join("%x%x%x" % (r >> 4, g >> 4, b >> 4) if a >= 110 else "." for r, g, b, a in canvas.getdata())
    if cells == "." * 256:
        return None
    return item["slug"], [item["title"][:40], str(item.get("hex") or "374151").lstrip("#"), cells]

if __name__ == "__main__":
    items = json.loads((SRC / "src" / "data" / "icons.json").read_text(encoding="utf-8"))
    items = items if isinstance(items, list) else items["icons"]
    items = [i for i in items if str(i.get("license")).startswith(ALLOWED) and (SRC / "public" / "icons" / i["slug"] / "default.svg").exists()]
    with Pool(maxtasksperchild=200) as pool:
        out = dict(filter(None, pool.map(pixelate, items, chunksize=20)))
    target = Path(__file__).resolve().parent.parent / "forge" / "library.json"
    target.write_text(json.dumps(out, sort_keys=True, separators=(",", ":")), encoding="utf-8", newline="\n")
    print(len(out), "of", len(items))
