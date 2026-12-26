# Arketype

An architectural display typeface built from parametric vector geometry.

![Arketype Type Specimen](specimen/banner.svg)

## Features

- **77 Glyphs**: Uppercase `A–Z`, lowercase `a–z`, lining numerals `0–9`, and basic punctuation (`. , : ; ! ? - – — ( ) ' " / &`).
- **Optical Disambiguation**: Barred capital `I` paired with curved-tail lowercase `l`, sculpted `1`, and a slashed `0` distinct from capital `O`.
- **OpenType Kerning**: Built-in `GPOS` kerning pairs for balanced display rhythm.
- **Production Formats**: Desktop OpenType (`.otf`), TrueType (`.ttf`), and compressed web font (`.woff2`).

## Installation

### Desktop
Install either `dist/Arketype-Regular.otf` or `dist/Arketype-Regular.ttf` using your OS font manager (Font Book on macOS, Fonts on Windows, or `~/.local/share/fonts/` on Linux).

### Web
Include `dist/arketype.css` (alongside the font files in `dist/`) and apply the family in CSS:

```css
@import "./dist/arketype.css";

h1 {
  font-family: "Arketype", sans-serif;
  font-weight: 400;
}
```

## Specimen

Open `specimen/index.html` in any modern browser to preview the compiled font across sizes and type live text.

## Building from Source

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python src/build.py
```

This deterministically compiles `dist/Arketype-Regular.otf`, `dist/Arketype-Regular.ttf`, `dist/Arketype-Regular.woff2`, and `dist/arketype.css`.

## Repository Layout

```text
arketype/
├── dist/
│   ├── Arketype-Regular.otf
│   ├── Arketype-Regular.ttf
│   ├── Arketype-Regular.woff2
│   └── arketype.css
├── specimen/
│   ├── banner.svg
│   └── index.html
├── src/
│   ├── build.py
│   ├── letters.py
│   └── numerals_punct.py
├── requirements.txt
└── README.md
```

## Metrics

| Property | Value |
| --- | --- |
| Units Per Em | 1000 |
| Cap Height | 700 |
| x-Height | 480 |
| Ascender | 800 |
| Descender | -200 |
