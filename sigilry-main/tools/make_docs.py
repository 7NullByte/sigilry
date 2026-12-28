"""Regenerates docs/ and BADGES.md. Run: python tools/make_docs.py"""
import re
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from forge.data import ANIMATIONS, GLYPHS, PRESETS, STYLES, THEMES
from forge.render import badge, emblem, stack

def word(x, y, text, size, fill):
    d = "".join(f"M{x + (i * 6 + c) * size} {y + r * size}h{size}v{size}h-{size}z"
                for i, ch in enumerate(text.upper()) if ch != " "
                for r, bits in enumerate(GLYPHS[ch]) for c in range(5) if bits & (16 >> c))
    return f'<path fill="{fill}" shape-rendering="crispEdges" d="{d}"/>'

def art(name, w, h, body):
    (ROOT / "docs" / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
        f'<rect width="{w}" height="{h}" rx="12" fill="#0c1020"/>{body}</svg>', encoding="utf-8", newline="\n")

def artwork():
    mark = emblem("sigil", {"message": "sigilry"}, 8, 8, 40, "#ffc93c")
    art("logo", 56, 56, mark)
    # pixel grid behind, then two rows of real badges drawn by the engine itself
    grid = "".join(f'<path d="M{x} 0V320" />' for x in range(30, 900, 30))
    grid += "".join(f'<path d="M0 {y}H900" />' for y in range(30, 320, 30))
    body = (f'<g stroke="#1b2142">{grid}</g><g transform="translate(183 36) scale(2)">{mark}</g>'
            + word(299, 52, "SIGILRY", 10, "#ffc93c") + word(265, 148, "BADGES WITH A MARK OF THEIR OWN", 2, "#eef1f7"))
    for y, style, ids in ((188, "sigil", "python,rust,docker,react"), (256, "keycap", "linux,typescript,postgres,go,git")):
        row = stack({"stack": ids, "cols": "5", "style": style})
        # both rows number their clip paths from 0, so give each row its own prefix
        row = row.replace('id="', f'id="{style}-').replace("url(#", f"url(#{style}-")
        width = float(re.search(r'width="([\d.]+)"', row)[1])
        body += f'<g transform="translate({450 - width * .65:g} {y}) scale(1.3)">{row}</g>'
    art("banner", 900, 320, body)
    for title in ("Use", "Styles", "Themes", "Animations", "Icons", "Personalize", "Parameters"):
        art("title-" + title.lower(), 900, 52, word(20, 12, title, 4, "#ffc93c"))

def save(name, q):
    (ROOT / "docs" / f"{name}.svg").write_text(badge(q), encoding="utf-8", newline="\n")

for old in (ROOT / "docs").glob("*.svg"):
    old.unlink()
artwork()
lines, current = ["# All badges", "", "Copy a link into any README."], None
for key, preset in PRESETS.items():
    save(key, {"preset": key})
    if preset["category"] != current:
        current = preset["category"]
        lines += ["", f"## {current.title()}", "", "| Badge | Link |", "|---|---|"]
    lines.append(f"| ![{key}](docs/{key}.svg) | `https://sigilry.vercel.app/api/badge?preset={key}` |")
for key in "javascript typescript python lua rust html css node oracle ovh git github figma adobecc illustrator indesign photoshop".split():
    save("icon-" + key, {"preset": key, "style": "icon"})
for style in STYLES:
    save("style-" + style, {"label": "style", "message": style, "style": style, "icon": "star"})
for theme in THEMES:
    save("theme-" + theme, {"label": "theme", "message": theme, "theme": theme})
for anim in ANIMATIONS:
    save("anim-" + anim, {"label": "anim", "message": anim, "anim": anim, "color": "purple"})
for name, q in {
    "colors": {"label": "your", "message": "colors", "style": "pill", "labelColor": "3b0764", "color": "f59e0b", "iconColor": "fde047", "icon": "star"},
    "gradient": {"label": "two", "message": "gradients", "style": "flat", "labelGradient": "7c3aed", "color": "db2777", "gradient": "f97316", "icon": "heart"},
    "border": {"label": "with", "message": "border", "style": "cut", "border": "ffc93c", "borderWidth": "2", "icon": "shield"},
    "text": {"label": "bold", "message": "serif", "style": "square", "font": "serif", "bold": "1", "case": "upper", "pad": "14"},
    "own": {"label": "my own", "message": "icon", "style": "keycap", "px": "3c42a581a599423c", "color": "0f766e"},
}.items():
    save("custom-" + name, q)
(ROOT / "BADGES.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
