# sigilry

Your own badges, served from a link. 76 ready-made badges, 8 styles, 20 pixel icons, live GitHub numbers. No dependencies.

## Use

```markdown
![python](https://YOUR-APP.vercel.app/api/badge?preset=python)
![custom](https://YOUR-APP.vercel.app/api/badge?label=coffee&message=42%20cups&icon=coffee&style=pill)
![stars](https://YOUR-APP.vercel.app/api/badge?github=stars&repo=OWNER/NAME)
```

Open `https://YOUR-APP.vercel.app` for the visual builder. All ready-made badges: [BADGES.md](BADGES.md).

## Styles

![flat](docs/style-flat.svg) ![square](docs/style-square.svg) ![plastic](docs/style-plastic.svg) ![pill](docs/style-pill.svg) ![big](docs/style-big.svg) ![pixel](docs/style-pixel.svg) ![neon](docs/style-neon.svg) ![outline](docs/style-outline.svg)

## Themes

![classic](docs/theme-classic.svg) ![midnight](docs/theme-midnight.svg) ![ocean](docs/theme-ocean.svg) ![forest](docs/theme-forest.svg) ![sunset](docs/theme-sunset.svg) ![candy](docs/theme-candy.svg) ![retro](docs/theme-retro.svg) ![mono](docs/theme-mono.svg)

## Animations

![none](docs/anim-none.svg) ![pulse](docs/anim-pulse.svg) ![shine](docs/anim-shine.svg) ![blink](docs/anim-blink.svg) ![float](docs/anim-float.svg)

## Parameters

| Name | Value |
|---|---|
| `preset` | id from BADGES.md |
| `label`, `message` | your text (40 and 60 characters) |
| `color`, `labelColor`, `textColor` | hex without `#`, or red, green, blue, yellow, orange, purple, pink, gray, black, white |
| `gradient` | second color of the right side |
| `style` | flat, square, plastic, pill, big, pixel, neon, outline |
| `theme` | classic, midnight, ocean, forest, sunset, candy, retro, mono |
| `icon` | none, star, heart, bolt, check, cross, fire, rocket, code, bug, lock, book, coffee, git, moon, sun, cat, box, gear, game, leaf |
| `anim` | none, pulse, shine, blink, float |
| `progress` | 0 to 100, draws a bar |
| `scale` | 0.5 to 4 |
| `radius` | corner radius |
| `github` | stars, forks, issues, watchers, license, language, release, lastcommit, size, followers, repos |
| `repo` / `user` | OWNER/NAME, or a user name for followers and repos |

Spaces in links are written as `%20`, and `+` as `%2B`.

## Deploy

Import the repository at [vercel.com/new](https://vercel.com/new) and press Deploy. Optionally set `GITHUB_TOKEN` to raise the GitHub API limit.

## Develop

```bash
python -m unittest discover -v
python tools/make_docs.py
python -m forge "preset=rust&style=big" badge.svg
```

Add a badge by adding one entry in `forge/data.py`, then run `make_docs.py`.
