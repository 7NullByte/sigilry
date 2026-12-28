"""Presets, icons and palettes. Add a line here to add a badge."""

import json
from pathlib import Path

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


# New entries: "id|Text|color|Monogram;..." (monogram is optional)
_MORE = {
    "languages": ("language", "mono", "assembly|Assembly|6e4c13|As;bash|Bash|3b7a3b|$_;clojure|Clojure|5881d8|Cj;cobol|COBOL|005ca5;crystal|Crystal|222222;d|D|b03931;erlang|Erlang|a90533;fsharp|F#|378bba;fortran|Fortran|734f96;gdscript|GDScript|355570|GD;groovy|Groovy|4298b8;julia|Julia|9558b2;matlab|MATLAB|e16737;nim|Nim|a88c00;objectivec|Objective-C|438eff|OC;ocaml|OCaml|c95d0e;pascal|Pascal|b0904a;perl|Perl|0298c3;powershell|PowerShell|012456|PS;prolog|Prolog|74283c;r|R|198ce7;scala|Scala|c22d40;solidity|Solidity|555566;sql|SQL|e38c00;vhdl|VHDL|7a5fa0;verilog|Verilog|848bf3;zig|Zig|c97a12;v|V|4f87c4;mojo|Mojo|d93a12;gleam|Gleam|b0489a;wasm|WebAssembly|654ff0|Wa;scss|SCSS|c6538c;markdown|Markdown|083fa1|Md;latex|LaTeX|008080|TeX;lisp|Lisp|3f8f5f;ada|Ada|02a08a;apex|Apex|1797c0;brainfuck|Brainfuck|2f2530|+-;elm|Elm|409bb0"),
    "frameworks": ("built with", "mono", "nuxt|Nuxt|00a86b;astro|Astro|bc52ee;remix|Remix|222222;solid|SolidJS|2c4f7c;express|Express|444444;nestjs|NestJS|e0234e;deno|Deno|222222;bun|Bun|8a6a3f;dotnet|.NET|512bd4|.N;electron|Electron|47848f;tauri|Tauri|b88a00;reactnative|React Native|1d7fa3|RN;qt|Qt|2d9c3f;bootstrap|Bootstrap|7952b3;jquery|jQuery|0769ad;threejs|Three.js|333333|3D;phoenix|Phoenix|d9480f;gin|Gin|008ecf;actix|Actix|7a3e2b;unreal|Unreal|222222|UE;bevy|Bevy|3b3b44;pygame|Pygame|3c8c3c"),
    "ai": ("ai", "sigil", "pytorch|PyTorch|ee4c2c;tensorflow|TensorFlow|d97200;keras|Keras|d00000;sklearn|scikit-learn|c96f10;numpy|NumPy|4d77cf;pandas|pandas|150458;jupyter|Jupyter|d9660f;opencv|OpenCV|5c3ee8;huggingface|Hugging Face|b38600;langchain|LangChain|1c5c4c;ollama|Ollama|333333;cuda|CUDA|5a8f00"),
    "cloud": ("cloud", "sigil", "aws|AWS|c46f00;azure|Azure|0078d4;gcp|Google Cloud|1a73e8;cloudflare|Cloudflare|d96c00;netlify|Netlify|00857d;heroku|Heroku|430098;digitalocean|DigitalOcean|0069ff;firebase|Firebase|c77c02;supabase|Supabase|249b6c;railway|Railway|4b2a7a;render|Render|2f7f6f;fly|Fly.io|7b3fe4"),
    "os": ("runs on", "box", "windows|Windows|0067b8;macos|macOS|555555;ubuntu|Ubuntu|c7481c;debian|Debian|a81d33;arch|Arch|1372a8;fedora|Fedora|3c6eb4;kali|Kali|2b6fb3;nixos|NixOS|5277c3;android|Android|2e8b57;ios|iOS|222222;raspberrypi|Raspberry Pi|a22846;freebsd|FreeBSD|ab2b28"),
    "devops": ("uses", "gear", "terraform|Terraform|7b42bc;ansible|Ansible|cc0000;jenkins|Jenkins|b52e31;grafana|Grafana|d96c00;prometheus|Prometheus|c9431f;gitlabci|GitLab CI|c9551c;helm|Helm|0f1689;bash-cli|CLI|333333;graphql|GraphQL|c90b7e;kafka|Kafka|231f20;rabbitmq|RabbitMQ|d95700;elasticsearch|Elasticsearch|00796b"),
    "social": ("find me on", "heart", "github|GitHub|24292f;gitlab|GitLab|c9551c;discord|Discord|5865f2;youtube|YouTube|cc0000;twitch|Twitch|9146ff;reddit|Reddit|d93a00;linkedin|LinkedIn|0a66c2;mastodon|Mastodon|563acc;bluesky|Bluesky|0560d6;telegram|Telegram|1c7fb5;email|Email|666666;website|Website|1f6feb"),
    "roles": ("role", "star", "frontend|frontend dev|1f6feb;backend|backend dev|2d6a4f;fullstack|full stack|7048e8;gamedev|game dev|c2255c;devops-role|DevOps|d9480f;security|security|9b1c1c;data|data science|0b7285;student|student|b08800;maintainer|maintainer|6e40c9;mobile|mobile dev|087f5b"),
    "projects": ("project", "rocket", "game|game|c2255c;cli|CLI tool|333333;library|library|1f6feb;api|API|009688;bot|bot|5865f2;website-project|website|d9480f;plugin|plugin|7048e8;template|template|0b7285;hackathon|hackathon|d9480f;learning|learning|b08800;privacy|privacy first|2d6a4f;nodeps|zero dependencies|111111;selfhosted|self-hosted|495057;offline|works offline|5c4033"),
}
for category, (label, default_icon, entries) in _MORE.items():
    for entry in entries.split(";"):
        key, text, color, *mono = entry.split("|")
        if key in PRESETS:
            raise ValueError("duplicate preset " + key)
        PRESETS[key] = {"category": category, "label": label, "message": text, "color": color,
                        "icon": default_icon, **({"mono": mono[0]} if mono else {})}

# The first languages get their own initials too
for key, mono in {"python": "Py", "javascript": "JS", "typescript": "TS", "rust": "Rs", "go": "Go", "java": "Jv",
                  "kotlin": "Kt", "swift": "Sw", "c": "C", "cpp": "C+", "csharp": "C#", "php": "php", "ruby": "Rb",
                  "lua": "Lu", "dart": "Dt", "elixir": "Ex", "haskell": "Hs", "shell": ">_", "html": "<>", "css": "{}"}.items():
    PRESETS[key].update(icon="mono", mono=mono)

# 8x8 pixel icons, one byte per row
ICONS = {k: bytes.fromhex(v) for k, v in {
    "star": "1818ff7e3c7e6642", "heart": "0066ffffff7e3c18", "bolt": "0e1c38fe7f1c3870", "check": "00010306cc783000",
    "cross": "c3663c18183c66c3", "fire": "10183c3e7effff7e", "rocket": "183c7e5a7effa581", "code": "002442c3c3422400",
    "bug": "423cff3cff3cbd42", "lock": "3c4242ffe7e7ffff", "book": "00e7dbdbdbdbff00", "coffee": "24489000fcfffc78",
    "git": "6066464448706060", "moon": "3c78f0e0e0f0783c", "sun": "915a3cffff3c5a89", "cat": "81c3ffdbffe77e3c",
    "box": "ff81ffa5a58181ff", "crown": "0099dbffffff00ff", "gem": "3c7effff7e3c1800", "skull": "3c7edbdbff7e5a5a",
    "ghost": "3c7edbffffffffa5", "music": "1f1f111111337700", "globe": "3c5ac3ffc35a3c00", "key": "70888870203828 30".replace(" ", ""), "gear": "185a7ee7e77e5a18", "game": "007effbdffffc300", "leaf": "070f3f7f7efc7880",
}.items()}

THEMES = {  # label color, message color
    "classic": ("1d2440", "2f49d1"), "midnight": ("0d1117", "6e40c9"), "ocean": ("03253a", "0077b6"),
    "forest": ("14281d", "2d6a4f"), "sunset": ("2d1b3d", "d9480f"), "candy": ("6a2c70", "c2255c"),
    "retro": ("0f380f", "306230"), "mono": ("111111", "666666"),
    "aurora": ("1b1140", "0ca678"),
}
STYLES = ("sigil", "gem", "banner", "stamp", "keycap", "cartridge", "cut", "slant", "ticket", "brick", "terminal",
          "pixel", "neon", "flat", "square", "plastic", "pill", "big", "outline", "icon", "icon-pixel")
ICON_STYLES = ("icon", "icon-pixel")  # square, no text
COMPACT_STYLES = ("flat", "square", "plastic", "pill", "outline")  # 20 px tall
FONTS = {"sans": "Verdana,DejaVu Sans,sans-serif", "serif": "Georgia,DejaVu Serif,serif",
         "mono": "Consolas,DejaVu Sans Mono,monospace", "round": "Trebuchet MS,Segoe UI,sans-serif"}
ANIMATIONS = ("none", "pulse", "shine", "blink", "float", "flow", "bounce", "shake", "jump", "slide", "flash")
GITHUB = ("stars", "forks", "issues", "watchers", "license", "language", "release", "lastcommit", "size", "followers", "repos")

# Original symbols for what a thing does (not product logos)
ICONS.update({k: bytes.fromhex(v) for k, v in {
    "cloud": "00183c7effff7e00",
    "server": "ffa1ff00ffa1ff00",
    "database": "7eff7e817e817e00",
    "window": "ffafff818181ff00",
    "terminal": "ff81a191ad81ff00",
    "phone": "7e424242427e667e",
    "laptop": "007e4242427eff00",
    "monitor": "ff818181ff187e00",
    "chip": "5aff42dbdb42ff5a",
    "eye": "003c429999423c00",
    "chat": "7effa5ffff7e3040",
    "envelope": "00ffc3a59981ff00",
    "camera": "0038fdcbcbfdfc00",
    "headset": "3c4281c3c3c30418",
    "briefcase": "3c24ffffe7ffff00",
    "megaphone": "030fffffff6f6300",
    "branch": "6066262428306060",
    "merge": "6060302824266660",
    "at": "3c4299a9a99e403e",
    "net": "c3db245a5a24dbc3",
    "layers": "187e18817e817e18",
    "grid": "eeeeee00eeeeee00",
    "chart": "8082908284a088ff",
    "table": "ffff91ff91ff91ff",
    "notebook": "7ec25ac25ac2427e",
    "link": "0e1329124894c870",
    "shield": "ffffc3dbdb422418",
    "plane": "01071b65f9141a10",
    "train": "7e42427e5a7e2442",
    "package": "186681e799995a18",
    "wrench": "0c18191f3f70e0c0",
    "puzzle": "1818fcfbfbfcfcfc",
    "plug": "2424ffff7e3c1818",
    "brush": "03070e1c3070f0e0",
    "wand": "40e0481c0e070300",
    "flask": "3c181824427eff7e",
    "cube": "186681c3a5995a18",
    "cursor": "80c0e0f0f8e09008",
}.items()})

# One symbol per preset; language presets keep their pixel initials
for key, name in {
    "react": "puzzle",
    "vue": "window",
    "svelte": "wand",
    "angular": "grid",
    "nextjs": "cursor",
    "node": "server",
    "django": "music",
    "flask": "flask",
    "fastapi": "plug",
    "rails": "train",
    "laravel": "layers",
    "spring": "gear",
    "tailwind": "brush",
    "godot": "game",
    "unity": "cube",
    "flutter": "phone",
    "nuxt": "layers",
    "astro": "star",
    "remix": "wand",
    "solid": "lock",
    "express": "plug",
    "nestjs": "grid",
    "deno": "terminal",
    "bun": "bolt",
    "dotnet": "window",
    "electron": "monitor",
    "tauri": "window",
    "reactnative": "phone",
    "qt": "window",
    "bootstrap": "grid",
    "jquery": "cursor",
    "threejs": "cube",
    "phoenix": "server",
    "gin": "bolt",
    "actix": "bolt",
    "unreal": "game",
    "bevy": "cube",
    "pygame": "game",
    "pytorch": "net",
    "tensorflow": "layers",
    "keras": "layers",
    "sklearn": "chart",
    "numpy": "grid",
    "pandas": "table",
    "jupyter": "notebook",
    "opencv": "eye",
    "huggingface": "chat",
    "langchain": "link",
    "ollama": "terminal",
    "cuda": "chip",
    "aws": "cloud",
    "azure": "cloud",
    "gcp": "globe",
    "cloudflare": "shield",
    "netlify": "rocket",
    "heroku": "layers",
    "digitalocean": "server",
    "firebase": "database",
    "supabase": "database",
    "railway": "train",
    "render": "monitor",
    "fly": "plane",
    "windows": "window",
    "macos": "laptop",
    "ubuntu": "terminal",
    "debian": "package",
    "arch": "wrench",
    "fedora": "server",
    "kali": "shield",
    "nixos": "puzzle",
    "android": "phone",
    "ios": "phone",
    "raspberrypi": "chip",
    "freebsd": "server",
    "github": "branch",
    "gitlab": "merge",
    "discord": "headset",
    "youtube": "camera",
    "twitch": "monitor",
    "reddit": "chat",
    "linkedin": "briefcase",
    "mastodon": "megaphone",
    "bluesky": "at",
    "telegram": "chat",
    "email": "envelope",
    "website": "globe",
}.items():
    PRESETS[key]["icon"] = name
    PRESETS[key].pop("mono", None)

# more symbols
ICONS.update({k: bytes.fromhex(v) for k, v in {
    "snake": "3b20203c04047800", "anchor": "1824187e18995a3c", "tree": "183c7e3c7eff1818", "drop": "08181c3c7e7e7e3c",
    "target": "3c4299a5a599423c", "feather": "03070f1e3c784080", "infinity": "0000669999660000", "orb": "3c5e9fffffff7e3c",
    "snow": "995a3ce7e73c5a99", "mountain": "0000081c36637fff", "hexagon": "183c7e7e7e7e3c18", "dice": "ff81a58181a581ff",
    "calc": "7e427e5a7e5a7e00", "brackets": "e7818181818181e7", "sum": "7e6030181830607e",
}.items()})

ICONS.update({k: bytes.fromhex(v) for k, v in {
    "user": "3c3c3c187effffff", "flag": "fcfffffc80808080", "bell": "183c3c7e7eff0018", "clock": "3c5a9999bd81423c",
    "pin": "3c7e667e3c181818", "home": "183c7effdbc3c3ff", "trophy": "ffff7e7e3c18187e", "gift": "66ffffe7e7e7e7ff",
    "bulb": "3c7e7e7e3c182418", "download": "1818187e3c1800ff", "upload": "183c7e18181800ff", "paw": "2466667e3c7effff66",
    "pencil": "060f1e3c78f0e0c0", "sword": "03070e5c386c4400", "question": "3c66060c18180018", "plus": "181818ffff181818",
}.items()})
ICONS["paw"] = ICONS["paw"][:8]

# Words in a badge's text that suggest a symbol, for badges with no icon chosen
KEYWORDS = dict(pair.split(":") for pair in (
    "made:user by:user author:user maintainer:user team:user version:package release:rocket build:wrench test:flask tests:flask "
    "passing:check failing:cross license:book docs:book documentation:book status:bell updated:clock last:clock uptime:clock "
    "location:pin home:home website:globe web:globe winner:trophy award:trophy free:gift donate:heart sponsor:heart love:heart "
    "idea:bulb downloads:download upload:upload contact:envelope mail:envelope email:envelope chat:chat security:shield "
    "open:lock source:code code:code new:plus help:question issues:bug bugs:bug stars:star forks:branch pets:paw game:game").split())
FALLBACK = "star bolt rocket fire gem crown leaf moon sun cube orb target flag bulb".split()

THEMES.update({"coffee": ("2b1d14", "8b5e3c"), "mint": ("06281f", "0f8a6d"), "rose": ("3a0d1f", "c9366b"), "sky": ("0c2d48", "1b7fc4"),
               "steel": ("1f2933", "52606d"), "blood": ("1a0000", "9b111e"), "neonpink": ("14001f", "c51d8a"), "olive": ("232b0c", "6b7b1f")})

# Languages use symbols instead of initials (use icon=mono to get letters back)
for pair in ("python:snake javascript:cursor typescript:check rust:wrench go:rocket java:coffee kotlin:crown swift:bolt "
             "c:chip cpp:layers csharp:music php:server ruby:heart lua:moon dart:target elixir:flask haskell:infinity "
             "shell:terminal html:window css:brush assembly:chip bash:terminal clojure:link cobol:briefcase crystal:snow "
             "d:mountain erlang:net fsharp:wand fortran:sum gdscript:game groovy:headset julia:dice matlab:brackets nim:crown "
             "objectivec:cube ocaml:tree pascal:calc perl:orb powershell:terminal prolog:puzzle r:chart scala:layers "
             "solidity:hexagon sql:database vhdl:chip verilog:plug zig:bolt v:check mojo:fire gleam:star wasm:package "
             "scss:brush markdown:notebook latex:book lisp:brackets ada:anchor apex:mountain brainfuck:skull elm:leaf").split():
    key, name = pair.split(":")
    PRESETS[key]["icon"] = name

for label, icon, entries in (("tested with", "check", "pytest=Pytest=0a9edc jest=Jest=99425b vitest=Vitest=5a8f29 playwright=Playwright=2d8a43 cypress=Cypress=26704f selenium=Selenium=3b8c2a"),
                             ("made with", "brush", "figma=Figma=a259ff blender=Blender=c96a00 gimp=GIMP=5c5543 inkscape=Inkscape=333333 aseprite=Aseprite=7d5a66 krita=Krita=2b6fb3")):
    for entry in entries.split():
        key, text, value = entry.split("=")
        PRESETS[key] = {"category": "testing" if icon == "check" else "design", "label": label, "message": text, "color": value, "icon": icon}

THEMES.update({"lava": ("2b0a0a", "e5383b"), "ice": ("0b2545", "277da1"), "gold": ("2b2100", "b08800"),
               "grape": ("240046", "9d4edd"), "slate": ("22262e", "56616f"), "matrix": ("001400", "0a7d28")})

for key, text, value in (("oracle", "Oracle", "c74634"), ("ovh", "OVH", "123f6d"), ("adobecc", "Adobe CC", "da1f26"),
                         ("photoshop", "Photoshop", "001e36"), ("illustrator", "Illustrator", "330000"), ("indesign", "InDesign", "49021f")):
    PRESETS[key] = {"category": "tools" if key in ("oracle", "ovh") else "design", "label": "uses", "message": text, "color": value, "icon": "brush"}

# More technologies. They appear once tools/fetch_logos.py found a logo for them.
EXTRA = {}
for category, names in {'languages': 'solid-js dart julia zig coffeescript=CoffeeScript purescript=PureScript sass=Sass less=Less yaml=YAML json=JSON xml=XML', 'frameworks': 'svelte redux vite=Vite webpack=Webpack babel=Babel esbuild=esbuild rollupdotjs=Rollup axios=Axios socketdotio=Socket.io prisma=Prisma sequelize=Sequelize trpc=tRPC fastify=Fastify hono=Hono koa=Koa symfony=Symfony wordpress=WordPress shopify=Shopify strapi=Strapi gatsby=Gatsby ember=Ember alpinedotjs=Alpine.js htmx=HTMX lit=Lit preact=Preact qwik=Qwik ionic=Ionic expo=Expo storybook=Storybook mui=MUI chakraui=Chakra shadcnui=shadcn/ui radixui=Radix framer=Framer', 'databases': 'mariadb=MariaDB neo4j=Neo4j couchdb=CouchDB influxdb=InfluxDB clickhouse=ClickHouse planetscale=PlanetScale neon=Neon turso=Turso duckdb=DuckDB cockroachlabs=CockroachDB appwrite=Appwrite pocketbase=PocketBase', 'tools': 'npm=npm yarn=Yarn pnpm=pnpm postman=Postman insomnia=Insomnia swagger=Swagger eslint=ESLint prettier=Prettier gradle=Gradle apachemaven=Maven cmake=CMake notion=Notion obsidian=Obsidian jira=Jira trello=Trello linear=Linear slack=Slack zoom=Zoom sentry=Sentry stripe=Stripe paypal=PayPal', 'editors': 'intellijidea=IntelliJ pycharm=PyCharm webstorm=WebStorm clion=CLion sublimetext=Sublime vim=Vim emacs=Emacs zed=Zed cursor=Cursor androidstudio=Android_Studio xcode=Xcode eclipseide=Eclipse', 'ai': 'openai=OpenAI anthropic=Anthropic claude=Claude gemini=Gemini mistralai=Mistral perplexity=Perplexity githubcopilot=Copilot replicate=Replicate', 'cloud': 'vultr=Vultr linode=Linode hetzner=Hetzner akamai=Akamai fastly=Fastly coolify=Coolify portainer=Portainer proxmox=Proxmox', 'design': 'canva=Canva sketch=Sketch affinity=Affinity premierepro=Premiere aftereffects=After_Effects lightroom=Lightroom davinciresolve=DaVinci framer=Framer', 'social': 'instagram=Instagram x=X facebook=Facebook tiktok=TikTok steam=Steam spotify=Spotify patreon=Patreon kofi=Ko-fi medium=Medium devdotto=DEV hashnode=Hashnode stackoverflow=Stack_Overflow codepen=CodePen matrix=Matrix'}.items():
    for entry in names.split():
        key, _, text = entry.partition("=")
        EXTRA.setdefault(key, {"category": category, "label": "uses", "message": (text or key.capitalize()).replace("_", " "), "icon": "package"})

# Official logos from theSVG, built by tools/fetch_logos.py
LOGOS = json.loads((Path(__file__).parent / "logos.json").read_text(encoding="utf-8")) if (Path(__file__).parent / "logos.json").exists() else {}
for key, preset in EXTRA.items():
    if key in LOGOS:
        PRESETS.setdefault(key, {**preset, "color": LOGOS[key].get("color", "374151")})
for key in LOGOS:
    PRESETS[key]["icon"] = "logo"
    PRESETS[key].pop("mono", None)

# 5x7 pixel font for the artwork
UPPER = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-!/:.·?,"
ROWS = ("0E11111F111111 1E11111E11111E 0E11101010110E 1E11111111111E 1F10101E10101F 1F10101E101010 0E11101711110F "
        "1111111F111111 0E04040404040E 0702020202120C 11121418141211 1010101010101F 111B1515111111 11191513111111 "
        "0E11111111110E 1E11111E101010 0E11111115120D 1E11111E141211 0F10100E01011E 1F040404040404 1111111111110E "
        "11111111110A04 1111111515150A 11110A040A1111 11110A04040404 1F01020408101F 0E11131519110E 040C040404040E "
        "0E11010204081F 1F02040201110E 02060A121F0202 1F101E0101110E 0608101E11110E 1F010204080808 0E11110E11110E "
        "0E11110F01020C 0000001F000000 04040404040004 01010204081010 00040000040000 00000000000004 00000004000000 "
        "0E110102040004 00000000000408").split()
GLYPHS = {c: [int(r[i:i + 2], 16) for i in range(0, 14, 2)] for c, r in zip(UPPER, ROWS)}

GLYPHS.update({c: [int(r[i:i + 2], 16) for i in range(0, 14, 2)] for c, r in {'#': '0A0A1F0A1F0A0A', '+': '0004041F040400', '$': '040F140E051E04', '_': '0000000000001F', '<': '02040810080402', '>': '08040201020408', '{': '06080810080806', '}': '0C02020102020C'}.items()})
