"""Presets, icons and palettes. Add a line here to add a badge."""

# category: (left label, "id=Text=color=icon" entries)
_PRESETS = {
    "languages": ("language", "python=Python=3776ab=code javascript=JavaScript=b89b00=code typescript=TypeScript=3178c6=code rust=Rust=b7410e=code go=Go=00add8=code java=Java=c1621a=coffee kotlin=Kotlin=7f52ff=code swift=Swift=f05138=bolt c=C=5c6bc0=code cpp=C++=00599c=code csharp=C#=239120=code php=PHP=777bb4=code ruby=Ruby=cc342d=heart lua=Lua=000080=moon dart=Dart=0175c2=code elixir=Elixir=6e4a7e=fire haskell=Haskell=5d4f85=code shell=Shell=3b7a3b=code html=HTML=e34f26=code css=CSS=1572b6=code"),
    "frameworks": ("built with", "react=React=087ea4=bolt vue=Vue=358d66=code svelte=Svelte=ff3e00=fire angular=Angular=dd0031=code nextjs=Next.js=222222=bolt node=Node.js=3c873a=code django=Django=0c4b33=code flask=Flask=333333=code fastapi=FastAPI=009688=bolt rails=Rails=cc0000=rocket laravel=Laravel=ff2d20=code spring=Spring=5fa04e=leaf tailwind=Tailwind=0891b2=code godot=Godot=478cbf=game unity=Unity=333333=game flutter=Flutter=027dfd=bolt"),
    "tools": ("uses", "git=Git=f05032=git docker=Docker=2496ed=box kubernetes=Kubernetes=326ce5=gear linux=Linux=333333=code vercel=Vercel=000000=bolt postgres=PostgreSQL=336791=box mysql=MySQL=4479a1=box redis=Redis=c6302b=box mongodb=MongoDB=3f8f3a=leaf sqlite=SQLite=003b57=box nginx=nginx=009639=gear actions=Actions=2088ff=gear vscode=VS-Code=007acc=code neovim=Neovim=57a143=leaf"),
    "status": ("status", "active=active=2ea44f=check maintained=maintained=2ea44f=check wip=in-progress=d29922=gear beta=beta=8957e5=bug alpha=alpha=bf4b8a=bug stable=stable=1f6feb=check experimental=experimental=db6d28=fire deprecated=deprecated=cf222e=cross archived=archived=6e7781=box paused=paused=6e7781=moon"),
    "community": ("community", "prs=PRs-welcome=2ea44f=git contributors=contributors-wanted=8957e5=heart opensource=open-source=1f6feb=heart firstissue=good-first-issue=7057ff=star help=help-wanted=008672=star sponsor=sponsor-me=bf3989=heart star=star-this-repo=b08800=star docs=read-the-docs=0969da=book"),
    "fun": ("made with", "love=love=e0245e=heart coffee=coffee=6f4e37=coffee night=late-nights=30336b=moon cats=cats=f4a259=cat magic=magic=7d3cff=star nobugs=zero-bugs-(maybe)=2ea44f=bug works=my-machine=57606a=check ship=ship-it=0969da=rocket"),
}

PRESETS = {}
for category, (label, entries) in _PRESETS.items():
    for entry in entries.split():
        key, text, color, icon = entry.split("=")
        PRESETS[key] = {"category": category, "label": label, "message": text.replace("-", " ") if category != "tools" else text.replace("VS-Code", "VS Code"),
                        "color": color, "icon": icon}

# 8x8 pixel icons, one byte per row
ICONS = {k: bytes.fromhex(v) for k, v in {
    "star": "1818ff7e3c7e6642", "heart": "0066ffffff7e3c18", "bolt": "0e1c38fe7f1c3870", "check": "00010306cc783000",
    "cross": "c3663c18183c66c3", "fire": "10183c3e7effff7e", "rocket": "183c7e5a7effa581", "code": "002442c3c3422400",
    "bug": "423cff3cff3cbd42", "lock": "3c4242ffe7e7ffff", "book": "00e7dbdbdbdbff00", "coffee": "24489000fcfffc78",
    "git": "66666666663c1818", "moon": "3c78f0e0e0f0783c", "sun": "915a3cffff3c5a89", "cat": "81c3ffdbffe77e3c",
    "box": "ff81ffa5a58181ff", "gear": "185a7ee7e77e5a18", "game": "007effbdffffc300", "leaf": "070f3f7f7efc7880",
}.items()}

THEMES = {  # label color, message color
    "classic": ("555555", "1f6feb"), "midnight": ("0d1117", "6e40c9"), "ocean": ("03253a", "0077b6"),
    "forest": ("14281d", "2d6a4f"), "sunset": ("2d1b3d", "d9480f"), "candy": ("6a2c70", "c2255c"),
    "retro": ("0f380f", "306230"), "mono": ("111111", "666666"),
}
STYLES = ("flat", "square", "plastic", "pill", "big", "pixel", "neon", "outline")
ANIMATIONS = ("none", "pulse", "shine", "blink", "float")
GITHUB = ("stars", "forks", "issues", "watchers", "license", "language", "release", "lastcommit", "size", "followers", "repos")
