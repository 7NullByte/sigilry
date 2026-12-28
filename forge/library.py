"""Every other theSVG logo: pixels are stored here, the smooth file is fetched when first asked for."""
import base64, json, re
from functools import lru_cache
from pathlib import Path
from urllib.request import urlopen
from .data import LOGOS

SOURCE = "https://cdn.jsdelivr.net/gh/glincker/thesvg@066b478145f23b4ebc4993865dcb5fb3b2920b48/public/icons/"
FILE = Path(__file__).parent / "library.json"
ICONS = json.loads(FILE.read_text(encoding="utf-8")) if FILE.exists() else {}

def uri(data):
    return "data:image/svg+xml;base64," + base64.b64encode(data).decode()

@lru_cache(maxsize=512)
def get(key):
    if key in LOGOS:
        return LOGOS[key]
    if key not in ICONS:
        return None
    paths, light = {}, []
    for n, (cell,) in enumerate(zip(re.findall(r"\.|[0-9a-f]{3}", ICONS[key][2]))):
        if cell != ".":
            paths[cell] = paths.get(cell, "") + f"M{n % 16} {n // 16}h1v1h-1z"
            r, g, b = (int(c, 16) * 17 for c in cell)
            light.append(.299 * r + .587 * g + .114 * b)
    body = "".join(f'<path fill="#{c}" d="{d}"/>' for c, d in paths.items())
    pix = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16" shape-rendering="crispEdges">{body}</svg>'
    mean = sum(light) / len(light)
    return {"pix": uri(pix.encode()), "dark": mean < 110, "white": mean > 220}

def preset(key):
    title, value, _ = ICONS[key]
    value = value if re.fullmatch(r"[0-9a-fA-F]{6}", value) else "374151"
    return {"label": "uses", "message": title, "color": value, "icon": "logo"}

@lru_cache(maxsize=128)
def fetch(key):
    with urlopen(f"{SOURCE}{key}/default.svg", timeout=4) as response:
        return uri(response.read(300_000))

def smooth(key):
    logo = get(key)
    if "svg" in logo:
        return logo["svg"]
    try:
        return fetch(key)
    except OSError:
        return logo["pix"]
