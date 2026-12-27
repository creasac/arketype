"""
Arketype Display Typeface — Font Compiler

Builds production desktop and web fonts directly from parametric SVG sources:
  - dist/Arketype-Regular.otf   (OpenType CFF, cubic outlines)
  - dist/Arketype-Regular.ttf   (TrueType, quadratic outlines)
  - dist/Arketype-Regular.woff2 (WOFF2 web font)
  - dist/arketype.css           (@font-face stylesheet)
"""
from __future__ import annotations

import os
import sys
import xml.etree.ElementTree as ET

import pathops
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.fontBuilder import FontBuilder
from fontTools.misc.timeTools import timestampNow
from fontTools.pens.areaPen import AreaPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.pens.reverseContourPen import ReverseContourPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.t2CharStringPen import T2CharStringPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.svgLib.path import parse_path
from fontTools.ttLib import TTFont

SRC_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(SRC_DIR)
DIST_DIR = os.path.join(ROOT_DIR, "dist")
SPECIMEN_DIR = os.path.join(ROOT_DIR, "specimen")

sys.path.insert(0, SRC_DIR)
from letters import build_lowercase_alphabet, build_uppercase_alphabet
from numerals_punct import build_numerals, build_punctuation

# ── Metrics ───────────────────────────────────────────────────────────────────
FAMILY_NAME = "Arketype"
STYLE_NAME = "Regular"
POSTSCRIPT_NAME = "Arketype-Regular"
VERSION_STR = "1.000"

UPM = 1000
CAP_HEIGHT = 700
ASCENDER = 800
DESCENDER = -200
SVG_CAP_H = 136.0
SVG_BASELINE_Y = 164.0
SVG_X_HEIGHT = 136.0 * 0.685
SCALE = CAP_HEIGHT / SVG_CAP_H
X_HEIGHT = round(SVG_X_HEIGHT * SCALE)

# Tight display sidebearing calibration (bakes crisp -0.05em optical rhythm as 0em default)
SIDE_PAD_SVG = -2.35
MATRIX = (SCALE, 0.0, 0.0, -SCALE, SIDE_PAD_SVG * SCALE, SVG_BASELINE_Y * SCALE)

# Standard Adobe Glyph List names
GLYPH_NAMES = {
    " ": "space",
    "0": "zero", "1": "one", "2": "two", "3": "three", "4": "four",
    "5": "five", "6": "six", "7": "seven", "8": "eight", "9": "nine",
    ".": "period", ",": "comma", ":": "colon", ";": "semicolon",
    "!": "exclam", "?": "question", "-": "hyphen", "–": "endash",
    "—": "emdash", "(": "parenleft", ")": "parenright", "'": "quotesingle",
    '"': "quotedbl", "/": "slash", "&": "ampersand",
    "%": "percent", "$": "dollar", "@": "at", "#": "numbersign",
    "+": "plus", "=": "equal", "*": "asterisk", "_": "underscore",
    "[": "bracketleft", "]": "bracketright", "{": "braceleft", "}": "braceright",
    "<": "less", ">": "greater", "\\": "backslash", "|": "bar",
    "~": "asciitilde", "^": "asciicircum", "`": "grave",
    "‘": "quoteleft", "’": "quoteright", "“": "quotedblleft", "”": "quotedblright",
    "…": "ellipsis", "•": "bullet", "·": "periodcentered",
}

# Optical kerning pairs (in SVG design units)
KERN_SVG = {
    ("A", "r"): -2, ("A", "R"): -2, ("I", "A"): -2, ("R", "K"): -3, ("K", "E"): -7,
    ("E", "P"): -2, ("P", "E"): -8, ("E", "D"): -2, ("D", "I"): -1, ("r", "k"): -6,
    ("k", "e"): -9, ("e", "p"): -2, ("p", "e"): -4, ("e", "d"): -4, ("i", "a"): -2,
    ("T", "h"): -6, ("T", "o"): -10, ("T", "e"): -10, ("T", "a"): -10, ("V", "a"): -10,
    ("W", "a"): -8, ("Y", "o"): -10, ("F", "o"): -8, ("P", "a"): -8, ("L", "T"): -12,
    ("A", "V"): -10, ("A", "W"): -8, ("A", "T"): -8, ("A", "Y"): -10,
    ("1", "9"): -4, ("1", "0"): -3, ("7", "0"): -8, ("7", "4"): -10, ("4", "7"): -6,
    ("2", "0"): -2, ("F", "."): -12, ("P", "."): -12, ("T", "."): -10, ("V", "."): -12,
    ("Y", "."): -12, ("W", "."): -10, ("r", "."): -8, ("r", ","): -8, ("v", "."): -8,
    ("w", "."): -8, ("y", "."): -8, ("t", "'"): -4, ("'", "s"): -6,
    ("t", "’"): -4, ("’", "s"): -6,
}


def glyph_name(ch: str) -> str:
    return GLYPH_NAMES.get(ch, ch)


def _draw_ellipse(pen, cx: float, cy: float, rx: float, ry: float) -> None:
    k = 0.5522847498
    kx, ky = rx * k, ry * k
    pen.moveTo((cx, cy - ry))
    pen.curveTo((cx + kx, cy - ry), (cx + rx, cy - ky), (cx + rx, cy))
    pen.curveTo((cx + rx, cy + ky), (cx + kx, cy + ry), (cx, cy + ry))
    pen.curveTo((cx - kx, cy + ry), (cx - rx, cy + ky), (cx - rx, cy))
    pen.curveTo((cx - rx, cy - ky), (cx - kx, cy - ry), (cx, cy - ry))
    pen.closePath()


def svg_to_pathops(svg_fragment: str) -> pathops.Path:
    """Parse an SVG glyph fragment into a single boolean-unioned pathops.Path in font units."""
    root = ET.fromstring(f"<g>{svg_fragment}</g>")
    shapes: list[pathops.Path] = []

    for elem in root:
        tag = elem.tag.split("}")[-1]
        p = pathops.Path()
        tpen = TransformPen(p.getPen(), MATRIX)
        if tag == "path":
            d = elem.attrib["d"]
            parse_path(d, tpen)
            fill_rule = elem.attrib.get("fill-rule", "nonzero")
            p.fillType = pathops.FillType.EVEN_ODD if fill_rule == "evenodd" else pathops.FillType.WINDING
            p.simplify(fix_winding=True)
            shapes.append(p)
        elif tag == "ellipse":
            _draw_ellipse(
                tpen,
                float(elem.attrib["cx"]),
                float(elem.attrib["cy"]),
                float(elem.attrib["rx"]),
                float(elem.attrib["ry"]),
            )
            p.fillType = pathops.FillType.WINDING
            p.simplify(fix_winding=True)
            shapes.append(p)

    if not shapes:
        return pathops.Path()

    merged = pathops.Path()
    pathops.union(shapes, merged.getPen())
    merged.fillType = pathops.FillType.WINDING
    merged.simplify(fix_winding=True)
    return merged


def _notdef_path() -> pathops.Path:
    """Clean framed box for .notdef."""
    p = pathops.Path()
    pen = p.getPen()
    # Outer rectangle (560 wide, 700 tall)
    pen.moveTo((60, 0))
    pen.lineTo((540, 0))
    pen.lineTo((540, 700))
    pen.lineTo((60, 700))
    pen.closePath()
    # Inner cutout
    pen.moveTo((115, 55))
    pen.lineTo((115, 645))
    pen.lineTo((485, 645))
    pen.lineTo((485, 55))
    pen.closePath()
    p.fillType = pathops.FillType.EVEN_ODD
    p.simplify(fix_winding=True)
    return p


def _signed_area(p: pathops.Path) -> float:
    ap = AreaPen()
    p.draw(ap)
    return ap.value


def _draw_oriented(p: pathops.Path, target_pen, want_clockwise: bool) -> None:
    """Draw pathops.Path into target_pen with guaranteed outer-contour winding."""
    area = _signed_area(p)
    # In Y-up font coordinates: area < 0 is clockwise (TTF), area > 0 is counter-clockwise (CFF)
    is_cw = area < 0
    if is_cw != want_clockwise:
        p.draw(ReverseContourPen(target_pen))
    else:
        p.draw(target_pen)


def _kern_fea(glyph_order: set[str]) -> str:
    lines = [
        "languagesystem DFLT dflt;",
        "languagesystem latn dflt;",
        "feature kern {",
    ]
    for (a, b), val in sorted(KERN_SVG.items()):
        ga, gb = glyph_name(a), glyph_name(b)
        if ga in glyph_order and gb in glyph_order:
            lines.append(f"  pos {ga} {gb} {round(val * SCALE)};")
    lines.append("} kern;")
    return "\n".join(lines)


def _configure_common_tables(fb: FontBuilder, cmap: dict[int, str], glyph_order: list[str], is_ttf: bool) -> None:
    fb.setupCharacterMap(cmap)
    fb.setupNameTable({
        "familyName": FAMILY_NAME,
        "styleName": STYLE_NAME,
        "uniqueFontIdentifier": f"{VERSION_STR};ARKT;{POSTSCRIPT_NAME}",
        "fullName": f"{FAMILY_NAME} {STYLE_NAME}",
        "version": f"Version {VERSION_STR}",
        "psName": POSTSCRIPT_NAME,
    })
    fb.setupOS2(
        version=4,
        sTypoAscender=ASCENDER,
        sTypoDescender=DESCENDER,
        sTypoLineGap=0,
        usWinAscent=ASCENDER,
        usWinDescent=abs(DESCENDER),
        sxHeight=X_HEIGHT,
        sCapHeight=CAP_HEIGHT,
        usWeightClass=400,
        usWidthClass=5,
        fsType=0,
        fsSelection=(1 << 6) | (1 << 7),  # REGULAR | USE_TYPO_METRICS
        achVendID="ARKT",
    )
    fb.setupHorizontalHeader(ascent=ASCENDER, descent=DESCENDER, lineGap=0)
    fb.setupPost(isFixedPitch=0)
    now = timestampNow()
    fb.setupHead(unitsPerEm=UPM, fontRevision=1.0, created=now, modified=now)
    addOpenTypeFeaturesFromString(fb.font, _kern_fea(set(glyph_order)))


def compile_fonts(glyphs: dict[str, dict]) -> None:
    os.makedirs(DIST_DIR, exist_ok=True)

    ordered_chars = (
        list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
        + list("abcdefghijklmnopqrstuvwxyz")
        + list("0123456789")
        + [
            ".", ",", ":", ";", "!", "?", "-", "–", "—", "(", ")", "'", '"', "/", "&",
            "%", "$", "@", "#", "+", "=", "*", "_", "[", "]", "{", "}", "<", ">", "\\", "|", "~", "^", "`",
            "‘", "’", "“", "”", "…", "•", "·",
        ]
    )

    glyph_order = [".notdef", "space"] + [glyph_name(ch) for ch in ordered_chars]
    cmap: dict[int, str] = {ord(" "): "space"}
    paths: dict[str, pathops.Path] = {".notdef": _notdef_path(), "space": pathops.Path()}
    advances: dict[str, int] = {".notdef": 600, "space": round(46.0 * SCALE)}

    for ch in ordered_chars:
        gname = glyph_name(ch)
        cmap[ord(ch)] = gname
        paths[gname] = svg_to_pathops(glyphs[ch]["svg"])
        advances[gname] = round((glyphs[ch]["adv"] + SIDE_PAD_SVG * 2.0) * SCALE)

    # ── 1. OpenType CFF (.otf) ────────────────────────────────────────────────
    fb_otf = FontBuilder(UPM, isTTF=False)
    fb_otf.setupGlyphOrder(glyph_order)

    charstrings = {}
    metrics_otf = {}
    for gname in glyph_order:
        adv = advances[gname]
        p = paths[gname]
        pen = T2CharStringPen(adv, None)
        if len(p) > 0:
            _draw_oriented(p, pen, want_clockwise=False)
            lsb = round(p.bounds[0])
        else:
            lsb = 0
        charstrings[gname] = pen.getCharString()
        metrics_otf[gname] = (adv, lsb)

    fb_otf.setupCFF(
        psName=POSTSCRIPT_NAME,
        fontInfo={"FullName": f"{FAMILY_NAME} {STYLE_NAME}", "FamilyName": FAMILY_NAME, "Weight": STYLE_NAME},
        charStringsDict=charstrings,
        privateDict={"defaultWidthX": 0, "nominalWidthX": 0},
    )
    fb_otf.setupHorizontalMetrics(metrics_otf)
    _configure_common_tables(fb_otf, cmap, glyph_order, is_ttf=False)

    otf_path = os.path.join(DIST_DIR, f"{POSTSCRIPT_NAME}.otf")
    fb_otf.save(otf_path)

    # ── 2. TrueType (.ttf) & WOFF2 (.woff2) ──────────────────────────────────
    fb_ttf = FontBuilder(UPM, isTTF=True)
    fb_ttf.setupGlyphOrder(glyph_order)

    glyf_table = {}
    metrics_ttf = {}
    for gname in glyph_order:
        adv = advances[gname]
        p = paths[gname]
        tt_pen = TTGlyphPen(None)
        if len(p) > 0:
            cu2qu_pen = Cu2QuPen(tt_pen, max_err=1.0, reverse_direction=False)
            _draw_oriented(p, cu2qu_pen, want_clockwise=True)
            lsb = round(p.bounds[0])
        else:
            lsb = 0
        glyf_table[gname] = tt_pen.glyph()
        metrics_ttf[gname] = (adv, lsb)

    fb_ttf.setupGlyf(glyf_table)
    fb_ttf.setupHorizontalMetrics(metrics_ttf)
    _configure_common_tables(fb_ttf, cmap, glyph_order, is_ttf=True)

    ttf_path = os.path.join(DIST_DIR, f"{POSTSCRIPT_NAME}.ttf")
    fb_ttf.save(ttf_path)

    woff2_path = os.path.join(DIST_DIR, f"{POSTSCRIPT_NAME}.woff2")
    fb_ttf.font.flavor = "woff2"
    fb_ttf.save(woff2_path)

    # ── 3. Web Stylesheet (dist/arketype.css) ─────────────────────────────────
    css_path = os.path.join(DIST_DIR, "arketype.css")
    with open(css_path, "w", encoding="utf-8") as fh:
        fh.write(
            "@font-face {\n"
            f'  font-family: "{FAMILY_NAME}";\n'
            f'  src: url("./{POSTSCRIPT_NAME}.woff2") format("woff2"),\n'
            f'       url("./{POSTSCRIPT_NAME}.otf") format("opentype"),\n'
            f'       url("./{POSTSCRIPT_NAME}.ttf") format("truetype");\n'
            "  font-weight: 400;\n"
            "  font-style: normal;\n"
            "  font-display: swap;\n"
            "}\n"
        )

    banner_light, banner_dark = render_readme_banners(otf_path)

    print(
        f"Built {len(glyph_order)} glyphs -> "
        f"{os.path.relpath(otf_path, ROOT_DIR)}, "
        f"{os.path.relpath(ttf_path, ROOT_DIR)}, "
        f"{os.path.relpath(woff2_path, ROOT_DIR)}, "
        f"{os.path.relpath(css_path, ROOT_DIR)}, "
        f"{os.path.relpath(banner_light, ROOT_DIR)}, "
        f"{os.path.relpath(banner_dark, ROOT_DIR)}"
    )


def render_readme_banners(otf_path: str) -> tuple[str, str]:
    """Render self-contained light and dark vector specimen banners from the compiled OTF."""
    os.makedirs(SPECIMEN_DIR, exist_ok=True)
    font = TTFont(otf_path)
    glyph_set = font.getGlyphSet()
    cmap = font.getBestCmap()
    hmtx = font["hmtx"].metrics

    svg_paths: dict[str, str] = {}
    for gname in font.getGlyphOrder():
        pen = SVGPathPen(glyph_set)
        glyph_set[gname].draw(pen)
        svg_paths[gname] = pen.getCommands()

    kern_fu = {(a, b): round(v * SCALE) for (a, b), v in KERN_SVG.items()}

    def typeset_fu(text: str, extra_track: float = 0.0) -> tuple[str, float]:
        x = 0.0
        parts: list[str] = []
        for idx, ch in enumerate(text):
            gname = cmap.get(ord(ch))
            if not gname:
                continue
            if idx > 0 and text[idx - 1] != " " and ch != " ":
                x += extra_track + kern_fu.get((text[idx - 1], ch), 0.0)
            d = svg_paths.get(gname, "")
            if d:
                parts.append(f'<path d="{d}" transform="translate({x:.1f} 0)"/>')
            x += hmtx[gname][0]
        return "".join(parts), x

    def place_line(
        text: str,
        x: float,
        baseline_y: float,
        font_size_px: float,
        color: str,
        extra_track: float = 0.0,
        max_width: float | None = None,
        align: str = "left",
    ) -> str:
        inner, total_w = typeset_fu(text, extra_track=extra_track)
        sc = font_size_px / UPM
        if max_width is not None and total_w * sc > max_width:
            sc = max_width / total_w
        draw_x = x - (total_w * sc) if align == "right" else x
        return (
            f'<g fill="{color}" transform="translate({draw_x:.1f} {baseline_y:.1f}) scale({sc:.5f} {-sc:.5f})">'
            f"{inner}</g>"
        )

    W, H = 1200, 540
    pad_x = 68.0
    inner_w = W - pad_x * 2

    themes = {
        "banner-light.svg": {
            "bg": "#FAF7F0",
            "border": "#DDD6C8",
            "rule": "#E4DEC9",
            "ink": "#0E0E10",
            "sub": "#2C2B30",
            "muted": "#6B665C",
        },
        "banner-dark.svg": {
            "bg": "#0D0E11",
            "border": "#262830",
            "rule": "#22242C",
            "ink": "#F5F2EA",
            "sub": "#C8C3B8",
            "muted": "#868178",
        },
    }

    written: list[str] = []
    for filename, t in themes.items():
        # Top display pair: ARKETYPE  arketype (fullcap + lowercap)
        pair_size = 96.0
        upper_inner, upper_w_fu = typeset_fu("ARKETYPE")
        pair_sc = pair_size / UPM
        upper_svg = (
            f'<g fill="{t["ink"]}" transform="translate({pad_x:.1f} 178.0) scale({pair_sc:.5f} {-pair_sc:.5f})">'
            f"{upper_inner}</g>"
        )
        lower_x = pad_x + upper_w_fu * pair_sc + 42.0
        lower_svg = place_line("arketype", lower_x, 178.0, pair_size, t["muted"])

        # Quote 1 — Richard Feynman
        q1_a = place_line(
            "“I would rather have questions that can’t be answered",
            pad_x,
            298.0,
            42.0,
            t["ink"],
            max_width=inner_w,
        )
        q1_b = place_line(
            "than answers that can’t be questioned.”",
            pad_x,
            354.0,
            42.0,
            t["ink"],
            max_width=inner_w,
        )
        q1_attr = place_line("— Richard Feynman", W - pad_x, 354.0, 26.0, t["muted"], align="right")

        # Quote 2 — Dieter Rams
        q2_left = place_line(
            "“Good design is as little design as possible.”",
            pad_x,
            476.0,
            30.0,
            t["sub"],
            max_width=inner_w - 240.0,
        )
        q2_right = place_line("— Dieter Rams", W - pad_x, 476.0, 24.0, t["muted"], align="right")

        banner = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Arketype Regular display typeface specimen">
  <rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="{t['bg']}" stroke="{t['border']}" stroke-width="2"/>

  <text x="{pad_x:.0f}" y="52" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="13" font-weight="600" letter-spacing="1.6" fill="{t['muted']}">ARKETYPE REGULAR · V1.000</text>
  <text x="{W - pad_x:.0f}" y="52" text-anchor="end" font-family="ui-monospace, SFMono-Regular, Menlo, Consolas, monospace" font-size="13" font-weight="500" letter-spacing="1.2" fill="{t['muted']}">103 GLYPHS · OTF · TTF · WOFF2</text>
  <line x1="{pad_x:.0f}" y1="72" x2="{W - pad_x:.0f}" y2="72" stroke="{t['rule']}" stroke-width="1"/>

  {upper_svg}
  {lower_svg}

  <line x1="{pad_x:.0f}" y1="228" x2="{W - pad_x:.0f}" y2="228" stroke="{t['rule']}" stroke-width="1"/>
  {q1_a}
  {q1_b}
  {q1_attr}

  <line x1="{pad_x:.0f}" y1="410" x2="{W - pad_x:.0f}" y2="410" stroke="{t['rule']}" stroke-width="1"/>
  {q2_left}
  {q2_right}
</svg>
"""
        out_path = os.path.join(SPECIMEN_DIR, filename)
        with open(out_path, "w", encoding="utf-8") as fh:
            fh.write(banner)
        written.append(out_path)

    return written[0], written[1]


def main() -> None:
    glyphs = {
        **build_uppercase_alphabet(),
        **build_lowercase_alphabet(),
        **build_numerals(),
        **build_punctuation(),
    }
    compile_fonts(glyphs)


if __name__ == "__main__":
    main()
