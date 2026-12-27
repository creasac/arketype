# Arketype

A custom typeface with 103 glyphs covering US English, numerals, and editorial punctuation.
Try it live at **[arketype.creasac.com](https://arketype.creasac.com)**.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="specimen/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="specimen/banner-light.svg">
  <img alt="Arketype Regular — Type Specimen" src="specimen/banner-dark.svg" width="100%">
</picture>

### Install

| Target | How to use |
| --- | --- |
| **Desktop** | Download [`Arketype-Regular.otf`](dist/Arketype-Regular.otf) (or [`.ttf`](dist/Arketype-Regular.ttf)) and double-click to install on macOS, Windows, or Linux (`~/.local/share/fonts/`). |
| **Web** | Serve [`dist/arketype.css`](dist/arketype.css) alongside [`Arketype-Regular.woff2`](dist/Arketype-Regular.woff2) and set `font-family: "Arketype", sans-serif;`. |
| **Specimen** | Visit [arketype.creasac.com](https://arketype.creasac.com) or serve [`index.html`](index.html) locally to type live and browse all 103 glyphs. |

<details>
<summary><strong>Build from source</strong></summary>

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python src/build.py
```

</details>
