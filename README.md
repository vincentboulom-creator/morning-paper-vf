# The morning paper

A small daily paper for one reader, delivered as an EPUB to a Kobo.

Each morning a scheduled Claude task reads `brief.md`, writes the day's edition into
`editions/`, builds it with `scripts/build_edition.py` and pushes the result. GitHub Pages
serves the `docs/` folder, and the Kobo's browser downloads the day's file from there.

## Changing the paper

| To change | Edit |
|---|---|
| The paper's name or tagline | `config.json` |
| What sections appear and how they are written | `brief.md` |
| The note on tomorrow's front page | `note.txt` (it is emptied after use) |
| Layout and cover | `scripts/build_edition.py` |

This repository is public, so anything written in `note.txt` can be read by anyone.

## Building by hand

```
pip install -r requirements.txt
python3 scripts/build_edition.py editions/2026-12-14.json
```

## Credits

The idea comes from [kobo-morning-paper](https://github.com/jstriblet/kobo-morning-paper)
by jstriblet (MIT). Fonts are UnifrakturMaguntia and PT Serif, both under the SIL Open
Font License.
