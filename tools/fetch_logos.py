"""Build forge/logos.json from theSVG. Run: python tools/fetch_logos.py PATH/TO/thesvg
Needs cairosvg and pillow (only for this script, not for the site)."""
import base64, io, json, sys
from pathlib import Path
import cairosvg
from PIL import Image
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from forge.data import PRESETS, EXTRA

ALIAS = {"rails": "ruby-on-rails rubyonrails", "tailwind": "tailwindcss tailwind-css", "unreal": "unrealengine unreal-engine",
         "cuda": "nvidia", "arch": "archlinux arch-linux", "kali": "kalilinux kali-linux", "raspberrypi": "raspberry-pi",
         "gitlabci": "gitlab", "scss": "sass", "wasm": "webassembly", "verilog": "systemverilog",
         "lisp": "common-lisp", "gdscript": "godot godotengine godot-engine", "pygame": "pygame python",
         "groovy": "apache-groovy apachegroovy",
         "cpp": "cplusplus c-plus-plus", "csharp": "c-sharp dotnet", "html": "html5", "css": "css3 css", "node": "nodedotjs nodejs",
         "nextjs": "nextdotjs next-js", "vue": "vuedotjs vue", "shell": "gnu-bash bash", "bash": "gnu-bash bash",
         "postgres": "postgresql", "actions": "github-actions", "vscode": "visual-studio-code vscode", "sklearn": "scikit-learn",
         "gcp": "google-cloud", "aws": "amazon-web-services aws", "adobecc": "adobe-creative-cloud", "photoshop": "photoshop adobe-photoshop",
         "illustrator": "illustrator adobe-illustrator", "indesign": "indesign adobe-indesign"}

def uri(data):
    return "data:image/svg+xml;base64," + base64.b64encode(data).decode()

out = {}
BRANDS = ("languages", "frameworks", "tools", "ai", "cloud", "os", "social", "devops", "testing", "design", "databases", "editors")
ALL = {**EXTRA, **PRESETS}
for key in [k for k, p in ALL.items() if p["category"] in BRANDS and k not in ("email", "website", "bash-cli")]:
    for slug in [*ALIAS.get(key, "").split(), key]:
        path = Path(sys.argv[1]) / "public" / "icons" / slug / "default.svg"
        if path.exists():
            break
    else:
        continue
    try:
        svg = path.read_bytes()
        if key not in PRESETS and len(svg) > 30000:
            continue
        big = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg, output_width=256, output_height=256))).convert("RGBA")
        big = big.crop(big.getbbox())
        big.thumbnail((16, 16), Image.BOX)
    except Exception as error:
        print("skipped", key, error)
        continue
    w, h = big.size
    dots = [(x, y, big.getpixel((x, y))) for y in range(h) for x in range(w)]
    dots = [(x, y, p) for x, y, p in dots if p[3] >= 110]
    if not dots:
        continue
    rects = "".join(f'<path fill="#{r:02x}{g:02x}{b:02x}" d="M{x + (16 - w) // 2} {y + (16 - h) // 2}h1v1h-1z"/>' for x, y, (r, g, b, a) in dots)
    pix = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 16 16" shape-rendering="crispEdges">{rects}</svg>'
    light = sum(.299 * r + .587 * g + .114 * b for _, _, (r, g, b, a) in dots) / len(dots)
    colored = [p for _, _, p in dots if max(p[:3]) - min(p[:3]) > 50]
    main = max(set(colored), key=colored.count)[:3] if colored else (55, 65, 81)
    main = tuple(int(v * .75) if sum(main) > 450 else v for v in main)  # keep white text readable
    out[key] = {"color": "%02x%02x%02x" % main, "svg": uri(svg), "pix": uri(pix.encode()), "dark": light < 110, "white": light > 220}
(ROOT / "forge" / "logos.json").write_text(json.dumps(out, sort_keys=True), encoding="utf-8", newline="\n")
print(len(out), "of", len(PRESETS), "| missing languages:", [k for k, p in PRESETS.items() if p["category"] == "languages" and k not in out])
