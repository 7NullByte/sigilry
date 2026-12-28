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
# Sigilry's own shapes. The older names still work in links but are not offered.
STYLES = ("sigil", "gem", "banner", "stamp", "keycap", "cartridge", "cut", "slant", "ticket", "brick", "terminal", "pixel", "neon")
LEGACY_STYLES = ("flat", "square", "plastic", "pill", "big", "outline")
ANIMATIONS = ("none", "pulse", "shine", "blink", "float", "flow")
GITHUB = ("stars", "forks", "issues", "watchers", "license", "language", "release", "lastcommit", "size", "followers", "repos")
