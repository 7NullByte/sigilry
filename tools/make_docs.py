"""Regenerates docs/ and BADGES.md. Run: python tools/make_docs.py"""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from forge.data import ANIMATIONS, PRESETS, STYLES, THEMES
from forge.render import badge

def save(name, q):
    (ROOT / "docs" / f"{name}.svg").write_text(badge(q), encoding="utf-8", newline="\n")

lines, current = ["# All badges", "", "Replace `YOUR-APP` with your Vercel domain."], None
for key, preset in PRESETS.items():
    save(key, {"preset": key})
    if preset["category"] != current:
        current = preset["category"]
        lines += ["", f"## {current.title()}", "", "| Badge | Link |", "|---|---|"]
    lines.append(f"| ![{key}](docs/{key}.svg) | `https://YOUR-APP.vercel.app/api/badge?preset={key}` |")
for style in STYLES:
    save("style-" + style, {"label": "style", "message": style, "style": style, "icon": "star"})
for theme in THEMES:
    save("theme-" + theme, {"label": "theme", "message": theme, "theme": theme})
for anim in ANIMATIONS:
    save("anim-" + anim, {"label": "anim", "message": anim, "anim": anim, "color": "purple"})
(ROOT / "BADGES.md").write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
