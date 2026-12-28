<div align="center">

![Sigilry](docs/banner.svg)

221 ready-made badges · 13 original shapes · 27 pixel icons · live GitHub numbers · no dependencies

[**Open the builder**](https://sigilry.vercel.app) · [All badges](BADGES.md) · [Parameters](#parameters)

</div>

<a id="use"></a>

## ![Use](docs/title-use.svg)

```markdown
![python](https://sigilry.vercel.app/api/badge?preset=python)
![custom](https://sigilry.vercel.app/api/badge?label=coffee&message=42%20cups&icon=coffee&style=gem)
![stars](https://sigilry.vercel.app/api/badge?github=stars&repo=OWNER/NAME)
![stack](https://sigilry.vercel.app/api/badge?stack=python,rust,docker,aws&cols=4)
![skill](https://sigilry.vercel.app/api/badge?label=rust&level=4&color=orange)
![review](https://sigilry.vercel.app/api/badge?label=fun&rating=5&style=ticket)
![launch](https://sigilry.vercel.app/api/badge?label=release&until=2027-06-01&style=terminal)
```

Open `https://sigilry.vercel.app` for the visual builder. All ready-made badges: [BADGES.md](BADGES.md).

`icon=sigil` draws an emblem generated from your text, and `icon=mono` draws its initials.

<a id="styles"></a>

## ![Styles](docs/title-styles.svg)

![flat](docs/style-flat.svg) ![square](docs/style-square.svg) ![plastic](docs/style-plastic.svg) ![pill](docs/style-pill.svg) ![big](docs/style-big.svg) ![pixel](docs/style-pixel.svg) ![neon](docs/style-neon.svg) ![outline](docs/style-outline.svg) ![sigil](docs/style-sigil.svg) ![cut](docs/style-cut.svg) ![slant](docs/style-slant.svg) ![ticket](docs/style-ticket.svg) ![brick](docs/style-brick.svg) ![terminal](docs/style-terminal.svg)

<a id="themes"></a>

## ![Themes](docs/title-themes.svg)

![classic](docs/theme-classic.svg) ![midnight](docs/theme-midnight.svg) ![ocean](docs/theme-ocean.svg) ![forest](docs/theme-forest.svg) ![sunset](docs/theme-sunset.svg) ![candy](docs/theme-candy.svg) ![retro](docs/theme-retro.svg) ![mono](docs/theme-mono.svg) ![aurora](docs/theme-aurora.svg)

<a id="animations"></a>

## ![Animations](docs/title-animations.svg)

![none](docs/anim-none.svg) ![pulse](docs/anim-pulse.svg) ![shine](docs/anim-shine.svg) ![blink](docs/anim-blink.svg) ![float](docs/anim-float.svg) ![flow](docs/anim-flow.svg)

<a id="parameters"></a>

## ![Parameters](docs/title-parameters.svg)

| Name | Value |
|---|---|
| `preset` | id from BADGES.md |
| `label`, `message` | your text (40 and 60 characters) |
| `color`, `labelColor`, `textColor` | hex without `#`, or red, green, blue, yellow, orange, purple, pink, gray, black, white |
| `gradient` | second color of the right side |
| `style` | sigil, gem, banner, stamp, keycap, cartridge, cut, slant, ticket, brick, terminal, pixel, neon (default sigil) |
| `theme` | classic, midnight, ocean, forest, sunset, candy, retro, mono, aurora |
| `icon` | none, mono, sigil, star, heart, bolt, check, cross, fire, rocket, code, bug, lock, book, coffee, git, moon, sun, cat, box, crown, gem, skull, ghost, music, globe, key, gear, game, leaf |
| `stack`, `cols` | up to 30 preset ids, badges per row |
| `level`, `rating`, `until` | 1 to 5, 1 to 5, YYYY-MM-DD |
| `anim` | none, pulse, shine, blink, float, flow |
| `progress` | 0 to 100, draws a bar |
| `scale` | 0.5 to 4 |
| `radius` | corner radius |
| `github` | stars, forks, issues, watchers, license, language, release, lastcommit, size, followers, repos |
| `repo` / `user` | OWNER/NAME, or a user name for followers and repos |

Spaces in links are written as `%20`, and `+` as `%2B`.

<a id="deploy"></a>

## ![Deploy](docs/title-deploy.svg)

Import the repository at [vercel.com/new](https://vercel.com/new) and press Deploy. Optionally set `GITHUB_TOKEN` to raise the GitHub API limit.

<a id="develop"></a>

## ![Develop](docs/title-develop.svg)

```bash
python -m unittest discover -v
python tools/make_docs.py
python -m forge "preset=rust&style=big" badge.svg
```

Add a badge by adding one entry in `forge/data.py`, then run `make_docs.py`.
