# nicolae-chedea.github.io

Source of [chedea.eu](https://chedea.eu), built with [Pelican](https://getpelican.com) and the
[Flex](https://github.com/alexandrevicenzi/Flex) theme. Pushing to `main` deploys it through
GitHub Actions.

## Editing

- `content/pages/welcome.md` is the home page.
- `content/pages/cv.md` is the CV. Keep it in step with LinkedIn.
- `content/extra/custom.css` holds the fonts, the CV page styles and its print layout.
- `templates/` holds the few theme templates this site replaces (the link-preview tags).

## Generated files

Two files in `content/` are produced by headless Chrome and committed. Regenerate them after
changing their source:

| File | Source | Command |
| --- | --- | --- |
| `content/pdf/Profile.pdf` | the CV page (`cv.md`, `custom.css`) | `make cv-pdf` |
| `content/images/social-card.png` | `tools/social-card.html` | `make social-card` |

The social card is the picture shown when a link to the site is shared.

## Building locally

```bash
python -m venv env && source env/bin/activate
pip install -r requirements.txt
git submodule update --init   # the Flex theme
make devserver                # http://localhost:8000
```

## Theme version

The deploy uses the Flex commit pinned as `theme-checkout` in `.github/workflows/pelican.yml`;
local builds use the `theme` submodule. Move both together when updating the theme.

## Fonts

Source Sans Pro is served from `content/fonts` (licence: `content/fonts/OFL.txt`), so the site
makes no requests to other hosts.
