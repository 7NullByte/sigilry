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
    row = stack({"stack": "python,rust,docker,react", "cols": "4"}).replace("<svg ", '<svg x="0" ', 1)
    width = float(re.search(r'width="([\d.]+)"', row)[1])
    art("banner", 900, 260, f'<g transform="translate(183 36) scale(2)">{mark}</g>'
        + word(299, 52, "SIGILRY", 10, "#ffc93c") + word(265, 148, "BADGES WITH A MARK OF THEIR OWN", 2, "#eef1f7")
        + f'<g transform="translate({450 - width * .75:g} 190) scale(1.5)">{row}</g>')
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
