<div align="center">

![Sigilry, badges with a mark of their own](docs/banner.svg)

**[Open the builder](https://sigilry.vercel.app)** · **[All badges](BADGES.md)**

![javascript](docs/icon-javascript.svg)
![typescript](docs/icon-typescript.svg)
![python](docs/icon-python.svg)
![lua](docs/icon-lua.svg)
![rust](docs/icon-rust.svg)
![html](docs/icon-html.svg)
![css](docs/icon-css.svg)
![node](docs/icon-node.svg)
![oracle](docs/icon-oracle.svg)
![ovh](docs/icon-ovh.svg)
![git](docs/icon-git.svg)
![github](docs/icon-github.svg)
![figma](docs/icon-figma.svg)
![adobecc](docs/icon-adobecc.svg)
![illustrator](docs/icon-illustrator.svg)
![indesign](docs/icon-indesign.svg)
![photoshop](docs/icon-photoshop.svg)

</div>

Sigilry makes README badges and icons. A badge is just a link: paste it and you're done.

## Quick start

```markdown
![Python](https://sigilry.vercel.app/api/badge?preset=python)
![Python icon](https://sigilry.vercel.app/api/badge?preset=python&style=icon)
![Python pixel icon](https://sigilry.vercel.app/api/badge?preset=python&style=icon-pixel)
![My stack](https://sigilry.vercel.app/api/badge?stack=javascript,typescript,python,rust,node,git&style=icon&cols=6)
```

## What you get

- Official logos, pixelated by default or smooth with `iconStyle=smooth`.
- 21 styles, color themes, animations and your own 8×8 or 16×16 icon.
- Live GitHub numbers: `?github=stars&repo=OWNER/NAME`.

## Parameters

| Name | Value |
|---|---|
| `iconStyle` | pixel (default), smooth: how the icon looks inside any badge |
| `preset` | id from BADGES.md |
| `label`, `message` | your text (40 and 60 characters) |
| `style` | sigil, gem, banner, stamp, keycap, cartridge, cut, slant, ticket, brick, terminal, pixel, neon, flat, square, plastic, pill, big, outline, icon, icon-pixel (icon only) |
| `theme` | classic, midnight, ocean, forest, sunset, candy, retro, mono, aurora, lava, ice, gold, grape, slate, matrix |
| `color`, `labelColor` | right and left background |
| `gradient`, `labelGradient` | second color of the right and left side |
| `textColor`, `labelTextColor`, `iconColor` | text and icon colors |
| `border`, `borderWidth` | border color, 0 to 4 |
| `font`, `bold`, `case` | sans, serif, mono, round; `1`; upper, lower |
| `pad`, `radius`, `scale` | 0 to 24, corner radius, 0.5 to 4 |
| `icon` | none, mono, sigil, logo, star, heart, bolt, check, cross, fire, rocket, code, bug, lock, book, coffee, git, moon, sun, cat, box, crown, gem, skull, ghost, music, globe, key, gear, game, leaf, cloud, server, database, window, terminal, phone, laptop, monitor, chip, eye, chat, envelope, camera, headset, briefcase, megaphone, branch, merge, at, net, layers, grid, chart, table, notebook, link, shield, plane, train, package, wrench, puzzle, plug, brush, wand, flask, cube, cursor, snake, anchor, tree, drop, target, feather, infinity, orb, snow, mountain, hexagon, dice, calc, brackets, sum |
| `px` | your icon: 16 hex digits (8×8) or 64 (16×16) |
| `anim`, `speed` | none, pulse, shine, blink, float, flow, bounce, shake; 0.25 to 4 |
| `progress` | 0 to 100, draws a bar |
| `level`, `rating`, `until` | 1 to 5, 1 to 5, YYYY-MM-DD |
| `stack`, `cols` | up to 30 preset ids, badges per row |
| `github` | stars, forks, issues, watchers, license, language, release, lastcommit, size, followers, repos |
| `repo` / `user` | OWNER/NAME, or a user name for followers and repos |

Colors are hex without `#`, or red, green, blue, yellow, orange, purple, pink, gray, black, white. Spaces in links are `%20`, and `+` is `%2B`.

## Run it yourself

```bash
python tools/serve.py       # http://localhost:8000
python -m unittest          # tests
python tools/make_docs.py   # rebuild docs/ and BADGES.md
```

To refresh logos: clone [theSVG](https://github.com/glincker/thesvg), `pip install cairosvg pillow`, then `python tools/fetch_logos.py ../thesvg`.

## Credits and license

Code: [MIT](LICENSE). Logos come from [theSVG](https://github.com/glincker/thesvg) (MIT library). Brand names and logos are trademarks of their owners and are not covered by this license.
