"""
Arketype Display Typeface — Numerals (0–9) & Basic Punctuation (. , : ; ! ? - – — ( ) ' " / &)
Designed to harmonize directly with Arketype's 52-letter Monumental Bell alphabet:
  - Cap height: y = 28.0, Baseline: y = 164.0 (136u cap height)
  - x-height: y = 70.8 (93.2u), Ascender: y = 26.0, Descender: y = 198.0
  - Uppercase stem ws = 28.5, horizontal bar hb = 19.5, bowl wb = 29.0, flare fl = 5.5, overshoot ov = 2.8
"""
import math
from letters import flared_stem


def build_numerals():
    y0, y1 = 28.0, 164.0
    ym = (y0 + y1) * 0.5  # 96.0
    ws = 28.5
    hb = 19.5
    wb = 28.5
    fl = 5.5
    ov = 2.8
    arch = 6.5
    g = {}

    # ── 0 — Tall modulated slashed oval (distinct from capital O) ─────────────
    ox = 8.0
    ow = 106.0
    ocx = ox + ow * 0.5  # 61.0
    o_in_l = ox + wb     # 36.5
    o_in_r = ox + ow - wb  # 85.5
    zero_path = (
        f"M {ocx:.1f},{y0 - ov:.1f} "
        f"C {ox + ow - 13:.1f},{y0 - ov:.1f} {ox + ow:.1f},{y0 + 24:.1f} {ox + ow:.1f},{ym:.1f} "
        f"C {ox + ow:.1f},{y1 - 24:.1f} {ox + ow - 13:.1f},{y1 + ov:.1f} {ocx:.1f},{y1 + ov:.1f} "
        f"C {ox + 13:.1f},{y1 + ov:.1f} {ox:.1f},{y1 - 24:.1f} {ox:.1f},{ym:.1f} "
        f"C {ox:.1f},{y0 + 24:.1f} {ox + 13:.1f},{y0 - ov:.1f} {ocx:.1f},{y0 - ov:.1f} Z "
        f"M {ocx:.1f},{y0 + hb - 0.5:.1f} "
        f"C {o_in_l + 6.5:.1f},{y0 + hb - 0.5:.1f} {o_in_l:.1f},{y0 + 34:.1f} {o_in_l:.1f},{ym:.1f} "
        f"C {o_in_l:.1f},{y1 - 34:.1f} {o_in_l + 6.5:.1f},{y1 - hb + 0.5:.1f} {ocx:.1f},{y1 - hb + 0.5:.1f} "
        f"C {o_in_r - 6.5:.1f},{y1 - hb + 0.5:.1f} {o_in_r:.1f},{y1 - 34:.1f} {o_in_r:.1f},{ym:.1f} "
        f"C {o_in_r:.1f},{y0 + 34:.1f} {o_in_r - 6.5:.1f},{y0 + hb - 0.5:.1f} {ocx:.1f},{y0 + hb - 0.5:.1f} Z"
    )
    zero_slash = "M 80.9,48.9 L 94.1,57.1 L 41.1,143.1 L 27.9,134.9 Z"
    g["0"] = {
        "adv": int(ox + ow + 8),
        "svg": f'<path fill="currentColor" fill-rule="evenodd" d="{zero_path}"/><path fill="currentColor" d="{zero_slash}"/>',
    }

    # ── 1 — Flared column + sculpted humanist top beak + grounded base bar ────
    x1 = 36.0
    stem_1 = flared_stem(x1, y0, y1, ws, 0, 0, 0, fl * 0.35)
    beak_1 = (
        f"M {x1 + 6:.1f},{y0:.1f} L {x1 + 2:.1f},{y0 + 21.0:.1f} "
        f"C {x1 - 7:.1f},{y0 + 27.0:.1f} {x1 - 17:.1f},{y0 + 31.5:.1f} {x1 - 24:.1f},{y0 + 34.0:.1f} "
        f"L {x1 - 28.5:.1f},{y0 + 18.0:.1f} "
        f"C {x1 - 14:.1f},{y0 + 14.5:.1f} {x1 - 2:.1f},{y0 + 8.0:.1f} {x1 + 4:.1f},{y0:.1f} Z"
    )
    base_1 = (
        f"M 11.0,{y1 - 17.5:.1f} L 89.0,{y1 - 17.5:.1f} "
        f"L 92.0,{y1:.1f} L 8.0,{y1:.1f} Z"
    )
    g["1"] = {
        "adv": 100,
        "svg": (
            f'<path fill="currentColor" d="{stem_1}"/>'
            f'<path fill="currentColor" d="{beak_1}"/>'
            f'<path fill="currentColor" d="{base_1}"/>'
        ),
    }

    # ── 2 — Broad humanist arch sweeping into crisp tapered baseline bar ──────
    two_path = (
        f"M 13.0,{y0 + 29.0:.1f} "
        f"C 21.5,{y0 + 9.0:.1f} 39.5,{y0 - ov:.1f} 61.5,{y0 - ov:.1f} "
        f"C 91.0,{y0 - ov:.1f} 109.5,{y0 + 14.0:.1f} 109.5,{y0 + 38.5:.1f} "
        f"C 109.5,{y0 + 60.5:.1f} 96.5,{y0 + 77.0:.1f} 68.5,{y0 + 99.5:.1f} "
        f"L 44.5,{y1 - hb:.1f} "
        f"L 111.0,{y1 - hb:.1f} L 107.5,{y1:.1f} "
        f"L 9.5,{y1:.1f} L 9.5,{y1 - 18.5:.1f} "
        f"L 54.0,{y0 + 84.5:.1f} "
        f"C 73.5,{y0 + 68.0:.1f} 81.0,{y0 + 55.5:.1f} 81.0,{y0 + 40.0:.1f} "
        f"C 81.0,{y0 + 25.5:.1f} 71.5,{y0 + 17.5:.1f} 57.5,{y0 + 17.5:.1f} "
        f"C 44.5,{y0 + 17.5:.1f} 35.5,{y0 + 24.5:.1f} 30.0,{y0 + 37.5:.1f} Z"
    )
    g["2"] = {"adv": 120, "svg": f'<path fill="currentColor" d="{two_path}"/>'}

    # ── 3 — Balanced double-curve (refined upper bowl, fuller lower belly) ────
    three_path = (
        f"M 14.5,{y0 + 20.5:.1f} "
        f"C 24.5,{y0 + 5.5:.1f} 40.5,{y0 - ov:.1f} 59.5,{y0 - ov:.1f} "
        f"C 88.5,{y0 - ov:.1f} 106.0,{y0 + 12.5:.1f} 106.0,{y0 + 34.5:.1f} "
        f"C 106.0,{y0 + 49.5:.1f} 96.5,{y0 + 60.0:.1f} 81.5,{y0 + 64.0:.1f} "
        f"C 100.5,{y0 + 68.5:.1f} 112.5,{y0 + 81.5:.1f} 112.5,{y0 + 100.5:.1f} "
        f"C 112.5,{y1 - 11.0:.1f} 92.5,{y1 + ov:.1f} 60.0,{y1 + ov:.1f} "
        f"C 36.5,{y1 + ov:.1f} 19.5,{y1 - 6.0:.1f} 9.5,{y1 - 19.5:.1f} "
        f"L 23.0,{y1 - 34.5:.1f} "
        f"C 31.5,{y1 - 24.0:.1f} 43.0,{y1 - 18.0:.1f} 58.0,{y1 - 18.0:.1f} "
        f"C 74.5,{y1 - 18.0:.1f} 84.0,{y1 - 25.5:.1f} 84.0,{y1 - 38.5:.1f} "
        f"C 84.0,{y1 - 53.0:.1f} 73.5,{y1 - 61.0:.1f} 54.0,{y1 - 61.0:.1f} "
        f"L 41.5,{y1 - 61.0:.1f} L 44.0,{y1 - 78.0:.1f} L 54.5,{y1 - 78.0:.1f} "
        f"C 70.5,{y1 - 78.0:.1f} 78.5,{y0 + 48.0:.1f} 78.5,{y0 + 36.5:.1f} "
        f"C 78.5,{y0 + 24.5:.1f} 69.5,{y0 + 17.5:.1f} 56.5,{y0 + 17.5:.1f} "
        f"C 44.5,{y0 + 17.5:.1f} 34.5,{y0 + 23.0:.1f} 27.5,{y0 + 33.0:.1f} Z"
    )
    g["3"] = {"adv": 122, "svg": f'<path fill="currentColor" d="{three_path}"/>'}

    # ── 4 — Flared right stem + bell diagonal + vaulted Arketype crossbar ─────
    x4_stem = 69.0
    bar4_y = 115.0
    stem_4 = flared_stem(x4_stem, y0, y1, ws, fl, fl, fl * 0.15, fl * 0.45)
    diag_4 = (
        f"M {x4_stem + 2:.1f},{y0:.1f} L {x4_stem + 12:.1f},{y0 + 24.0:.1f} "
        f"C {x4_stem - 10:.1f},{y0 + 53.0:.1f} 44.5,{y0 + 79.0:.1f} 32.5,{bar4_y + 4.0:.1f} "
        f"L 7.0,{bar4_y + 4.0:.1f} L 7.0,{bar4_y:.1f} "
        f"C 26.5,{y0 + 62.0:.1f} 48.5,{y0 + 30.0:.1f} {x4_stem - 5:.1f},{y0:.1f} Z"
    )
    bar_4 = (
        f"M 7.0,{bar4_y:.1f} "
        f"Q 60.0,{bar4_y - arch * 0.55:.1f} 116.5,{bar4_y:.1f} "
        f"L 113.5,{bar4_y + hb:.1f} "
        f"Q 60.0,{bar4_y + hb - arch * 0.55:.1f} 7.0,{bar4_y + hb:.1f} Z"
    )
    g["4"] = {
        "adv": 124,
        "svg": (
            f'<path fill="currentColor" d="{stem_4}"/>'
            f'<path fill="currentColor" d="{diag_4}"/>'
            f'<path fill="currentColor" d="{bar_4}"/>'
        ),
    }

    # ── 5 — Tapered top bar + sturdy stem + generous humanist lower belly ─────
    five_path = (
        f"M 23.0,{y0:.1f} L 106.0,{y0:.1f} L 102.5,{y0 + hb:.1f} "
        f"L 44.5,{y0 + hb:.1f} L 41.0,{y0 + 53.0:.1f} "
        f"C 47.0,{y0 + 49.5:.1f} 55.0,{y0 + 47.5:.1f} 64.5,{y0 + 47.5:.1f} "
        f"C 94.5,{y0 + 47.5:.1f} 113.5,{y0 + 64.5:.1f} 113.5,{y0 + 91.5:.1f} "
        f"C 113.5,{y1 - 12.0:.1f} 93.0,{y1 + ov:.1f} 60.5,{y1 + ov:.1f} "
        f"C 36.5,{y1 + ov:.1f} 19.0,{y1 - 6.0:.1f} 9.5,{y1 - 19.5:.1f} "
        f"L 23.5,{y1 - 34.5:.1f} "
        f"C 31.5,{y1 - 24.0:.1f} 43.0,{y1 - 18.0:.1f} 58.0,{y1 - 18.0:.1f} "
        f"C 75.5,{y1 - 18.0:.1f} 85.0,{y1 - 27.5:.1f} 85.0,{y0 + 92.5:.1f} "
        f"C 85.0,{y0 + 75.5:.1f} 74.5,{y0 + 65.5:.1f} 57.5,{y0 + 65.5:.1f} "
        f"C 46.5,{y0 + 65.5:.1f} 38.0,{y0 + 69.5:.1f} 31.5,{y0 + 75.5:.1f} "
        f"L 15.5,{y0 + 70.5:.1f} Z"
    )
    g["5"] = {"adv": 122, "svg": f'<path fill="currentColor" d="{five_path}"/>'}

    # ── 6 — Sweeping upper humanist arch + modulated lower bowl ───────────────
    six_outer = (
        f"M 99.5,{y0 + 10.5:.1f} "
        f"C 90.0,{y0 + 2.0:.1f} 78.0,{y0 - ov:.1f} 64.5,{y0 - ov:.1f} "
        f"C 28.0,{y0 - ov:.1f} 9.5,{y0 + 28.0:.1f} 9.5,{y0 + 76.0:.1f} "
        f"C 9.5,{y1 - 17.0:.1f} 27.5,{y1 + ov:.1f} 62.0,{y1 + ov:.1f} "
        f"C 94.5,{y1 + ov:.1f} 113.5,{y1 - 16.5:.1f} 113.5,{y0 + 91.5:.1f} "
        f"C 113.5,{y0 + 65.0:.1f} 95.5,{y0 + 48.0:.1f} 67.5,{y0 + 48.0:.1f} "
        f"C 51.5,{y0 + 48.0:.1f} 41.0,{y0 + 53.0:.1f} 36.0,{y0 + 61.5:.1f} "
        f"C 37.5,{y0 + 34.5:.1f} 47.5,{y0 + 18.0:.1f} 66.5,{y0 + 18.0:.1f} "
        f"C 76.0,{y0 + 18.0:.1f} 83.5,{y0 + 21.0:.1f} 89.5,{y0 + 27.0:.1f} Z "
        # Counter hole (wound opposite)
        f"M 62.0,{y0 + 66.0:.1f} "
        f"C 47.0,{y0 + 66.0:.1f} 37.5,{y0 + 76.5:.1f} 37.5,{y0 + 92.5:.1f} "
        f"C 37.5,{y1 - 26.5:.1f} 46.5,{y1 - 17.5:.1f} 62.0,{y1 - 17.5:.1f} "
        f"C 77.5,{y1 - 17.5:.1f} 86.0,{y1 - 26.5:.1f} 86.0,{y0 + 92.5:.1f} "
        f"C 86.0,{y0 + 76.5:.1f} 77.0,{y0 + 66.0:.1f} 62.0,{y0 + 66.0:.1f} Z"
    )
    g["6"] = {"adv": 122, "svg": f'<path fill="currentColor" fill-rule="evenodd" d="{six_outer}"/>'}

    # ── 7 — Crisp tapered top bar + concave bell-flared descending stroke ─────
    seven_path = (
        f"M 8.0,{y0:.1f} L 112.0,{y0:.1f} L 112.0,{y0 + 18.5:.1f} "
        f"C 91.5,{y0 + 51.0:.1f} 73.5,{y0 + 91.5:.1f} 62.5,{y1:.1f} "
        f"L 29.0,{y1:.1f} "
        f"C 41.0,{y0 + 92.0:.1f} 58.5,{y0 + 52.0:.1f} 80.5,{y0 + hb:.1f} "
        f"L 11.5,{y0 + hb:.1f} Z"
    )
    g["7"] = {"adv": 119, "svg": f'<path fill="currentColor" d="{seven_path}"/>'}

    # ── 8 — Balanced double oval (upper slightly slimmer, lower fuller) ───────
    e_cx = 61.0
    eight_path = (
        f"M {e_cx:.1f},{y0 - ov:.1f} "
        f"C 89.5,{y0 - ov:.1f} 106.5,{y0 + 11.5:.1f} 106.5,{y0 + 32.5:.1f} "
        f"C 106.5,{y0 + 47.0:.1f} 98.0,{y0 + 57.5:.1f} 84.5,{y0 + 63.0:.1f} "
        f"C 101.5,{y0 + 69.0:.1f} 113.0,{y0 + 82.0:.1f} 113.0,{y0 + 100.5:.1f} "
        f"C 113.0,{y1 - 12.5:.1f} 93.0,{y1 + ov:.1f} {e_cx:.1f},{y1 + ov:.1f} "
        f"C 29.0,{y1 + ov:.1f} 9.0,{y1 - 12.5:.1f} 9.0,{y0 + 100.5:.1f} "
        f"C 9.0,{y0 + 82.0:.1f} 20.5,{y0 + 69.0:.1f} 37.5,{y0 + 63.0:.1f} "
        f"C 24.0,{y0 + 57.5:.1f} 15.5,{y0 + 47.0:.1f} 15.5,{y0 + 32.5:.1f} "
        f"C 15.5,{y0 + 11.5:.1f} 32.5,{y0 - ov:.1f} {e_cx:.1f},{y0 - ov:.1f} Z "
        # Upper counter
        f"M {e_cx:.1f},{y0 + 17.0:.1f} "
        f"C 48.0,{y0 + 17.0:.1f} 41.5,{y0 + 23.5:.1f} 41.5,{y0 + 35.0:.1f} "
        f"C 41.5,{y0 + 47.0:.1f} 48.5,{y0 + 55.0:.1f} {e_cx:.1f},{y0 + 55.0:.1f} "
        f"C 73.5,{y0 + 55.0:.1f} 80.5,{y0 + 47.0:.1f} 80.5,{y0 + 35.0:.1f} "
        f"C 80.5,{y0 + 23.5:.1f} 74.0,{y0 + 17.0:.1f} {e_cx:.1f},{y0 + 17.0:.1f} Z "
        # Lower counter
        f"M {e_cx:.1f},{y0 + 73.0:.1f} "
        f"C 45.5,{y0 + 73.0:.1f} 36.5,{y0 + 82.0:.1f} 36.5,{y0 + 97.5:.1f} "
        f"C 36.5,{y1 - 25.0:.1f} 46.0,{y1 - 17.5:.1f} {e_cx:.1f},{y1 - 17.5:.1f} "
        f"C 76.0,{y1 - 17.5:.1f} 85.5,{y1 - 25.0:.1f} 85.5,{y0 + 97.5:.1f} "
        f"C 85.5,{y0 + 82.0:.1f} 76.5,{y0 + 73.0:.1f} {e_cx:.1f},{y0 + 73.0:.1f} Z"
    )
    g["8"] = {"adv": 122, "svg": f'<path fill="currentColor" fill-rule="evenodd" d="{eight_path}"/>'}

    # ── 9 — Optical 180° twin of 6 (balanced upper bowl + sweeping tail) ──────
    nine_path = (
        f"M 23.5,{y1 - 10.5:.1f} "
        f"C 33.0,{y1 - 2.0:.1f} 45.0,{y1 + ov:.1f} 58.5,{y1 + ov:.1f} "
        f"C 95.0,{y1 + ov:.1f} 113.5,{y1 - 28.0:.1f} 113.5,{y1 - 76.0:.1f} "
        f"C 113.5,{y0 + 17.0:.1f} 95.5,{y0 - ov:.1f} 61.0,{y0 - ov:.1f} "
        f"C 28.5,{y0 - ov:.1f} 9.5,{y0 + 16.5:.1f} 9.5,{y1 - 91.5:.1f} "
        f"C 9.5,{y1 - 65.0:.1f} 27.5,{y1 - 48.0:.1f} 55.5,{y1 - 48.0:.1f} "
        f"C 70.5,{y1 - 48.0:.1f} 81.5,{y1 - 53.5:.1f} 87.5,{y1 - 62.5:.1f} "
        f"C 86.5,{y1 - 34.5:.1f} 76.0,{y1 - 18.0:.1f} 56.5,{y1 - 18.0:.1f} "
        f"C 47.0,{y1 - 18.0:.1f} 39.5,{y1 - 21.0:.1f} 33.5,{y1 - 27.0:.1f} Z "
        # Counter hole
        f"M 61.0,{y1 - 66.0:.1f} "
        f"C 76.0,{y1 - 66.0:.1f} 85.5,{y1 - 76.5:.1f} 85.5,{y1 - 92.5:.1f} "
        f"C 85.5,{y0 + 26.5:.1f} 76.5,{y0 + 17.5:.1f} 61.0,{y0 + 17.5:.1f} "
        f"C 45.5,{y0 + 17.5:.1f} 37.0,{y0 + 26.5:.1f} 37.0,{y1 - 92.5:.1f} "
        f"C 37.0,{y1 - 76.5:.1f} 46.0,{y1 - 66.0:.1f} 61.0,{y1 - 66.0:.1f} Z"
    )
    g["9"] = {"adv": 122, "svg": f'<path fill="currentColor" fill-rule="evenodd" d="{nine_path}"/>'}

    return g


def build_punctuation():
    y0, y1, ya, yd = 28.0, 164.0, 26.0, 198.0
    yx = y1 - 136.0 * 0.685  # 70.84
    ov = 2.8
    g = {}

    def oval_dot(cx, cy, rx=15.5, ry=14.8):
        return f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="currentColor"/>'

    def comma_tail_path(cx, cy, rx=15.2, ry=14.5):
        # Sculpted head + smooth tapered calligraphic tail curving down-left
        return (
            f"M {cx:.1f},{cy - ry:.1f} "
            f"C {cx + rx * 0.92:.1f},{cy - ry:.1f} {cx + rx:.1f},{cy - ry * 0.35:.1f} {cx + rx:.1f},{cy + 1.5:.1f} "
            f"C {cx + rx:.1f},{cy + 21.5:.1f} {cx + 6.5:.1f},{cy + 36.0:.1f} {cx - 10.5:.1f},{cy + 43.0:.1f} "
            f"L {cx - 16.5:.1f},{cy + 31.5:.1f} "
            f"C {cx - 4.5:.1f},{cy + 27.0:.1f} {cx + 1.5:.1f},{cy + 20.5:.1f} {cx + 2.5:.1f},{cy + 13.5:.1f} "
            f"C {cx + 0.5:.1f},{cy + 14.0:.1f} {cx - 1.0:.1f},{cy + ry:.1f} {cx - 2.0:.1f},{cy + ry:.1f} "
            f"C {cx - rx:.1f},{cy + ry:.1f} {cx - rx:.1f},{cy + ry * 0.35:.1f} {cx - rx:.1f},{cy:.1f} "
            f"C {cx - rx:.1f},{cy - ry * 0.65:.1f} {cx - rx * 0.72:.1f},{cy - ry:.1f} {cx:.1f},{cy - ry:.1f} Z"
        )

    # ── . — Period (optical oval matching i/j tittle) ─────────────────────────
    g["."] = {"adv": 48, "svg": oval_dot(24.0, y1 - 13.8, 15.6, 14.8)}

    # ── , — Comma (matching oval head + sculpted downward tail) ───────────────
    g[","] = {"adv": 52, "svg": f'<path fill="currentColor" d="{comma_tail_path(27.0, y1 - 14.0)}"/>'}

    # ── : — Colon (x-height & baseline aligned oval dots) ─────────────────────
    g[":"] = {
        "adv": 48,
        "svg": oval_dot(24.0, yx + 15.5, 15.2, 14.5) + oval_dot(24.0, y1 - 13.8, 15.2, 14.5),
    }

    # ── ; — Semicolon (upper oval dot + lower comma) ──────────────────────────
    g[";"] = {
        "adv": 52,
        "svg": (
            oval_dot(27.0, yx + 15.5, 15.2, 14.5)
            + f'<path fill="currentColor" d="{comma_tail_path(27.0, y1 - 14.0)}"/>'
        ),
    }

    # ── ! — Sculpted lapidary blade + matching baseline dot ───────────────────
    ex_cx = 28.0
    excl_blade = (
        f"M {ex_cx - 16.5:.1f},{y0:.1f} L {ex_cx + 16.5:.1f},{y0:.1f} "
        f"C {ex_cx + 14.5:.1f},{y0 + 26.0:.1f} {ex_cx + 11.5:.1f},{y0 + 62.0:.1f} {ex_cx + 8.5:.1f},122.0 "
        f"L {ex_cx - 8.5:.1f},122.0 "
        f"C {ex_cx - 11.5:.1f},{y0 + 62.0:.1f} {ex_cx - 14.5:.1f},{y0 + 26.0:.1f} {ex_cx - 16.5:.1f},{y0:.1f} Z"
    )
    g["!"] = {
        "adv": 56,
        "svg": f'<path fill="currentColor" d="{excl_blade}"/>' + oval_dot(ex_cx, y1 - 13.8, 15.4, 14.6),
    }

    # ── ? — Humanist arch sweeping smoothly into neck + baseline dot ──────────
    q_cx = 50.0
    q_stem = (
        f"M 11.0,{y0 + 25.0:.1f} "
        f"C 19.0,{y0 + 7.5:.1f} 34.5,{y0 - ov:.1f} 55.5,{y0 - ov:.1f} "
        f"C 83.5,{y0 - ov:.1f} 100.5,{y0 + 12.5:.1f} 100.5,{y0 + 35.5:.1f} "
        f"C 100.5,{y0 + 55.5:.1f} 88.5,{y0 + 66.5:.1f} 73.5,{y0 + 74.5:.1f} "
        f"C 64.5,{y0 + 79.5:.1f} 61.0,{y0 + 84.0:.1f} 60.0,122.0 "
        f"L 40.5,122.0 "
        f"C 41.0,{y0 + 76.5:.1f} 46.5,{y0 + 68.0:.1f} 58.0,{y0 + 60.5:.1f} "
        f"C 68.5,{y0 + 53.5:.1f} 73.0,{y0 + 47.0:.1f} 73.0,{y0 + 36.5:.1f} "
        f"C 73.0,{y0 + 24.5:.1f} 64.5,{y0 + 17.5:.1f} 52.0,{y0 + 17.5:.1f} "
        f"C 40.5,{y0 + 17.5:.1f} 32.5,{y0 + 23.5:.1f} 27.5,{y0 + 34.5:.1f} Z"
    )
    g["?"] = {
        "adv": 108,
        "svg": f'<path fill="currentColor" d="{q_stem}"/>' + oval_dot(q_cx, y1 - 13.8, 15.4, 14.6),
    }

    # ── - — Hyphen (crisp tapered bar centered optically at y = 109) ──────────
    hy_y = 109.0
    hy_h = 18.0
    g["-"] = {
        "adv": 72,
        "svg": f'<path fill="currentColor" d="M 10.0,{hy_y - hy_h * 0.5:.1f} L 63.5,{hy_y - hy_h * 0.5:.1f} L 61.5,{hy_y + hy_h * 0.5:.1f} L 8.0,{hy_y + hy_h * 0.5:.1f} Z"/>',
    }

    # ── – — En Dash ───────────────────────────────────────────────────────────
    en_h = 16.5
    g["–"] = {
        "adv": 100,
        "svg": f'<path fill="currentColor" d="M 9.0,{hy_y - en_h * 0.5:.1f} L 92.0,{hy_y - en_h * 0.5:.1f} L 90.5,{hy_y + en_h * 0.5:.1f} L 7.5,{hy_y + en_h * 0.5:.1f} Z"/>',
    }

    # ── — — Em Dash ───────────────────────────────────────────────────────────
    em_h = 16.0
    g["—"] = {
        "adv": 148,
        "svg": f'<path fill="currentColor" d="M 8.0,{hy_y - em_h * 0.5:.1f} L 141.0,{hy_y - em_h * 0.5:.1f} L 139.5,{hy_y + em_h * 0.5:.1f} L 6.5,{hy_y + em_h * 0.5:.1f} Z"/>',
    }

    # ── ( and ) — Calligraphic modulated parentheses (y = 16..182, optically centered) ──
    p_top, p_bot = 16.0, 182.0
    p_mid = (p_top + p_bot) * 0.5  # 99.0
    lparen = (
        f"M 47.0,{p_top:.1f} L 59.5,{p_top + 6.5:.1f} "
        f"C 42.5,{p_top + 31.0:.1f} 33.5,{p_mid - 30.0:.1f} 33.5,{p_mid:.1f} "
        f"C 33.5,{p_mid + 30.0:.1f} 42.5,{p_bot - 31.0:.1f} 59.5,{p_bot - 6.5:.1f} "
        f"L 47.0,{p_bot:.1f} "
        f"C 24.5,{p_bot - 22.0:.1f} 10.5,{p_mid + 36.0:.1f} 10.5,{p_mid:.1f} "
        f"C 10.5,{p_mid - 36.0:.1f} 24.5,{p_top + 22.0:.1f} 47.0,{p_top:.1f} Z"
    )
    rparen = (
        f"M 21.0,{p_top:.1f} "
        f"C 43.5,{p_top + 22.0:.1f} 57.5,{p_mid - 36.0:.1f} 57.5,{p_mid:.1f} "
        f"C 57.5,{p_mid + 36.0:.1f} 43.5,{p_bot - 22.0:.1f} 21.0,{p_bot:.1f} "
        f"L 8.5,{p_bot - 6.5:.1f} "
        f"C 25.5,{p_bot - 31.0:.1f} 34.5,{p_mid + 30.0:.1f} 34.5,{p_mid:.1f} "
        f"C 34.5,{p_mid - 30.0:.1f} 25.5,{p_top + 31.0:.1f} 8.5,{p_top + 6.5:.1f} Z"
    )
    g["("] = {"adv": 66, "svg": f'<path fill="currentColor" d="{lparen}"/>'}
    g[")"] = {"adv": 66, "svg": f'<path fill="currentColor" d="{rparen}"/>'}

    # ── ' and " — Sculpted lapidary hanging quotes (y = 28..72) ───────────────
    def quote_wedge(cx):
        return (
            f"M {cx - 12.2:.1f},{y0:.1f} L {cx + 12.2:.1f},{y0:.1f} "
            f"C {cx + 11.0:.1f},{y0 + 16.5:.1f} {cx + 7.8:.1f},{y0 + 31.0:.1f} {cx + 4.8:.1f},{y0 + 44.5:.1f} "
            f"L {cx - 4.8:.1f},{y0 + 44.5:.1f} "
            f"C {cx - 7.8:.1f},{y0 + 31.0:.1f} {cx - 11.0:.1f},{y0 + 16.5:.1f} {cx - 12.2:.1f},{y0:.1f} Z"
        )

    g["'"] = {"adv": 38, "svg": f'<path fill="currentColor" d="{quote_wedge(19.0)}"/>'}
    g['"'] = {
        "adv": 74,
        "svg": f'<path fill="currentColor" d="{quote_wedge(21.5)}"/><path fill="currentColor" d="{quote_wedge(52.5)}"/>',
    }

    # ── / — Architectural solidus (y = 20..176) ───────────────────────────────
    slash_path = (
        "M 66.0,20.0 L 90.0,20.0 "
        "C 73.0,66.0 49.0,130.0 30.0,176.0 "
        "L 6.0,176.0 "
        "C 25.0,130.0 49.0,66.0 66.0,20.0 Z"
    )
    g["/"] = {"adv": 96, "svg": f'<path fill="currentColor" d="{slash_path}"/>'}

    # ── & — Classic Humanist Encyclopedia Ampersand ───────────────────────────
    # Refined upper loop + balanced lower belly + crisp horizontal baseline exit foot matching R/K
    amp_path = (
        "M 56.5,25.2 "
        "C 80.5,25.2 95.5,37.0 95.5,56.0 "
        "C 95.5,70.5 86.0,81.5 69.0,90.5 "
        "L 88.5,114.0 "
        "C 93.5,105.5 96.5,96.5 98.5,86.0 "
        "L 122.0,86.0 "
        "C 118.5,103.5 112.5,118.5 103.5,131.0 "
        "C 111.5,141.5 119.5,152.5 129.0,164.0 "
        "L 96.0,164.0 "
        "L 86.5,153.5 "
        "C 75.5,162.5 62.0,166.8 46.5,166.8 "
        "C 21.5,166.8 7.5,152.5 7.5,131.5 "
        "C 7.5,112.0 18.0,99.0 36.5,90.0 "
        "C 27.0,80.0 21.5,69.5 21.5,57.5 "
        "C 21.5,37.5 35.5,25.2 56.5,25.2 Z "
        # Upper loop counter (counter-clockwise, slightly airier)
        "M 56.0,42.0 "
        "C 47.0,42.0 42.0,48.0 42.0,57.0 "
        "C 42.0,64.5 46.0,71.5 54.5,79.5 "
        "C 67.5,72.5 74.0,65.5 74.0,56.5 "
        "C 74.0,47.5 67.5,42.0 56.0,42.0 Z "
        # Lower belly counter (counter-clockwise)
        "M 47.5,103.0 "
        "C 36.5,109.5 31.5,118.5 31.5,129.0 "
        "C 31.5,141.0 39.5,148.5 51.5,148.5 "
        "C 61.0,148.5 68.5,145.5 74.5,140.0 "
        "L 47.5,103.0 Z"
    )
    g["&"] = {"adv": 135, "svg": f'<path fill="currentColor" fill-rule="evenodd" d="{amp_path}"/>'}

    # ── % — Percent (modulated oval rings + architectural solidus) ────────────
    def ring_oval(cx, cy, rx, ry, sw_x, sw_y):
        k = 0.55228475
        irx, iry = rx - sw_x, ry - sw_y
        return (
            f"M {cx:.1f},{cy - ry:.1f} "
            f"C {cx + rx * k:.1f},{cy - ry:.1f} {cx + rx:.1f},{cy - ry * k:.1f} {cx + rx:.1f},{cy:.1f} "
            f"C {cx + rx:.1f},{cy + ry * k:.1f} {cx + rx * k:.1f},{cy + ry:.1f} {cx:.1f},{cy + ry:.1f} "
            f"C {cx - rx * k:.1f},{cy + ry:.1f} {cx - rx:.1f},{cy + ry * k:.1f} {cx - rx:.1f},{cy:.1f} "
            f"C {cx - rx:.1f},{cy - ry * k:.1f} {cx - rx * k:.1f},{cy - ry:.1f} {cx:.1f},{cy - ry:.1f} Z "
            f"M {cx:.1f},{cy - iry:.1f} "
            f"C {cx - irx * k:.1f},{cy - iry:.1f} {cx - irx:.1f},{cy - iry * k:.1f} {cx - irx:.1f},{cy:.1f} "
            f"C {cx - irx:.1f},{cy + iry * k:.1f} {cx - irx * k:.1f},{cy + iry:.1f} {cx:.1f},{cy + iry:.1f} "
            f"C {cx + irx * k:.1f},{cy + iry:.1f} {cx + irx:.1f},{cy + iry * k:.1f} {cx + irx:.1f},{cy:.1f} "
            f"C {cx + irx:.1f},{cy - iry * k:.1f} {cx + irx * k:.1f},{cy - iry:.1f} {cx:.1f},{cy - iry:.1f} Z"
        )

    pct_slash = "M 99.0,26.0 L 120.0,26.0 C 99.0,70.0 74.0,122.0 52.0,166.0 L 31.0,166.0 C 53.0,122.0 78.0,70.0 99.0,26.0 Z"
    g["%"] = {
        "adv": 152,
        "svg": (
            f'<path fill="currentColor" fill-rule="evenodd" d="{ring_oval(37.0, 57.5, 29.0, 31.5, 14.5, 12.0)}"/>'
            f'<path fill="currentColor" fill-rule="evenodd" d="{ring_oval(115.0, 134.5, 29.0, 31.5, 14.5, 12.0)}"/>'
            f'<path fill="currentColor" d="{pct_slash}"/>'
        ),
    }

    # ── $ — Sculpted Arketype S pierced by a centered lapidary vertical bar ───
    dollar_s = (
        "M 107.0,45.5 "
        "C 97.0,32.5 81.5,25.2 61.5,25.2 "
        "C 31.5,25.2 13.5,41.0 13.5,63.5 "
        "C 13.5,85.0 29.0,96.5 57.5,104.0 "
        "C 78.5,109.5 87.0,115.0 87.0,127.0 "
        "C 87.0,140.5 75.0,147.8 57.5,147.8 "
        "C 40.5,147.8 29.0,141.5 21.0,130.5 "
        "L 7.0,146.5 "
        "C 17.5,160.5 34.5,166.8 57.5,166.8 "
        "C 91.5,166.8 113.5,150.0 113.5,124.5 "
        "C 113.5,101.0 97.5,89.5 67.5,81.8 "
        "C 46.5,76.5 39.5,71.5 39.5,61.0 "
        "C 39.5,49.5 49.0,43.8 63.0,43.8 "
        "C 76.5,43.8 86.0,49.0 93.0,59.0 Z"
    )
    dollar_bar = flared_stem(53.5, 12.0, 180.0, 15.0, 2.0, 2.0, 2.0, 2.0)
    g["$"] = {
        "adv": 122,
        "svg": f'<path fill="currentColor" d="{dollar_s}"/><path fill="currentColor" d="{dollar_bar}"/>',
    }

    # ── # — Hash / Number sign (slightly slanted architectural lattice) ───────
    h_s1 = "M 41.0,28.0 L 61.0,28.0 L 45.0,164.0 L 25.0,164.0 Z"
    h_s2 = "M 87.0,28.0 L 107.0,28.0 L 91.0,164.0 L 71.0,164.0 Z"
    h_b1 = "M 12.0,62.0 L 122.0,62.0 L 120.0,79.5 L 10.0,79.5 Z"
    h_b2 = "M 6.0,112.5 L 116.0,112.5 L 114.0,130.0 L 4.0,130.0 Z"
    g["#"] = {
        "adv": 128,
        "svg": (
            f'<path fill="currentColor" d="{h_s1}"/>'
            f'<path fill="currentColor" d="{h_s2}"/>'
            f'<path fill="currentColor" d="{h_b1}"/>'
            f'<path fill="currentColor" d="{h_b2}"/>'
        ),
    }

    # ── @ — Humanist commercial at sign ───────────────────────────────────────
    at_outer = (
        "M 119.5,155.5 "
        "C 107.5,165.0 91.5,170.5 73.5,170.5 "
        "C 31.5,170.5 7.5,142.5 7.5,100.5 "
        "C 7.5,55.5 34.5,24.5 77.5,24.5 "
        "C 118.0,24.5 144.5,50.5 144.5,89.5 "
        "C 144.5,121.0 128.5,140.5 107.5,140.5 "
        "C 96.5,140.5 90.0,134.5 89.5,125.0 "
        "C 83.0,134.0 74.0,139.0 62.5,139.0 "
        "C 44.5,139.0 34.0,124.5 34.0,101.5 "
        "C 34.0,75.0 49.0,57.5 69.5,57.5 "
        "C 80.5,57.5 88.5,62.5 92.5,70.5 "
        "L 95.5,60.0 L 113.0,60.0 L 106.5,113.0 "
        "C 105.5,120.5 107.5,124.5 112.5,124.5 "
        "C 122.0,124.5 129.0,111.5 129.0,90.5 "
        "C 129.0,59.5 108.5,39.5 77.0,39.5 "
        "C 44.5,39.5 24.5,63.5 24.5,100.5 "
        "C 24.5,134.0 43.0,155.5 74.5,155.5 "
        "C 89.0,155.5 101.5,151.0 111.5,143.5 Z "
        # Inner 'a' counter (counter-clockwise)
        "M 70.5,73.5 "
        "C 59.5,73.5 52.0,84.5 52.0,100.5 "
        "C 52.0,115.0 58.0,123.5 68.0,123.5 "
        "C 79.0,123.5 87.0,112.0 87.0,95.5 "
        "C 87.0,81.5 80.5,73.5 70.5,73.5 Z"
    )
    g["@"] = {"adv": 154, "svg": f'<path fill="currentColor" fill-rule="evenodd" d="{at_outer}"/>'}

    # ── + = < > ~ — Harmonized operator suite centered on y = 104 ─────────────
    op_y = 104.0
    op_w = 17.5

    # +
    plus_h = f"M 11.0,{op_y - op_w * 0.5:.1f} L 97.0,{op_y - op_w * 0.5:.1f} L 97.0,{op_y + op_w * 0.5:.1f} L 11.0,{op_y + op_w * 0.5:.1f} Z"
    plus_v = f"M {54.0 - op_w * 0.5:.1f},{op_y - 43.0:.1f} L {54.0 + op_w * 0.5:.1f},{op_y - 43.0:.1f} L {54.0 + op_w * 0.5:.1f},{op_y + 43.0:.1f} L {54.0 - op_w * 0.5:.1f},{op_y + 43.0:.1f} Z"
    g["+"] = {"adv": 108, "svg": f'<path fill="currentColor" d="{plus_h}"/><path fill="currentColor" d="{plus_v}"/>'}

    # =
    eq_gap = 19.0
    eq_t = f"M 11.0,{op_y - eq_gap - op_w * 0.5:.1f} L 97.0,{op_y - eq_gap - op_w * 0.5:.1f} L 97.0,{op_y - eq_gap + op_w * 0.5:.1f} L 11.0,{op_y - eq_gap + op_w * 0.5:.1f} Z"
    eq_b = f"M 11.0,{op_y + eq_gap - op_w * 0.5:.1f} L 97.0,{op_y + eq_gap - op_w * 0.5:.1f} L 97.0,{op_y + eq_gap + op_w * 0.5:.1f} L 11.0,{op_y + eq_gap + op_w * 0.5:.1f} Z"
    g["="] = {"adv": 108, "svg": f'<path fill="currentColor" d="{eq_t}"/><path fill="currentColor" d="{eq_b}"/>'}

    # < and >
    lt_path = (
        f"M 93.0,{op_y - 42.0:.1f} L 93.0,{op_y - 23.0:.1f} "
        f"L 36.5,{op_y:.1f} L 93.0,{op_y + 23.0:.1f} "
        f"L 93.0,{op_y + 42.0:.1f} L 12.0,{op_y + 8.5:.1f} "
        f"L 12.0,{op_y - 8.5:.1f} Z"
    )
    gt_path = (
        f"M 15.0,{op_y - 42.0:.1f} L 96.0,{op_y - 8.5:.1f} "
        f"L 96.0,{op_y + 8.5:.1f} L 15.0,{op_y + 42.0:.1f} "
        f"L 15.0,{op_y + 23.0:.1f} L 71.5,{op_y:.1f} "
        f"L 15.0,{op_y - 23.0:.1f} Z"
    )
    g["<"] = {"adv": 108, "svg": f'<path fill="currentColor" d="{lt_path}"/>'}
    g[">"] = {"adv": 108, "svg": f'<path fill="currentColor" d="{gt_path}"/>'}

    # ~ — Calligraphic tilde centered at y = 104
    tilde_path = (
        f"M 9.0,{op_y + 11.0:.1f} "
        f"C 12.5,{op_y - 12.5:.1f} 23.5,{op_y - 22.0:.1f} 37.5,{op_y - 22.0:.1f} "
        f"C 50.5,{op_y - 22.0:.1f} 60.5,{op_y - 9.0:.1f} 71.5,{op_y - 9.0:.1f} "
        f"C 79.5,{op_y - 9.0:.1f} 84.5,{op_y - 14.5:.1f} 87.5,{op_y - 22.5:.1f} "
        f"L 99.5,{op_y - 12.5:.1f} "
        f"C 95.5,{op_y + 10.5:.1f} 84.5,{op_y + 20.5:.1f} 70.5,{op_y + 20.5:.1f} "
        f"C 57.5,{op_y + 20.5:.1f} 47.5,{op_y + 7.5:.1f} 36.5,{op_y + 7.5:.1f} "
        f"C 28.5,{op_y + 7.5:.1f} 23.5,{op_y + 13.0:.1f} 20.5,{op_y + 21.0:.1f} Z"
    )
    g["~"] = {"adv": 108, "svg": f'<path fill="currentColor" d="{tilde_path}"/>'}

    # ── * — 5-petaled sculpted lapidary asterisk ──────────────────────────────
    ast_cx, ast_cy = 44.0, 58.0
    ast_petals = []
    for i in range(5):
        ang = -math.pi / 2 + i * (2.0 * math.pi / 5.0)
        ca, sa = math.cos(ang), math.sin(ang)
        nx, ny = -sa, ca
        r_tip = 31.0
        w_base = 5.8
        w_tip = 9.2
        p1 = (ast_cx + nx * w_base, ast_cy + ny * w_base)
        p2 = (ast_cx + ca * r_tip + nx * w_tip, ast_cy + sa * r_tip + ny * w_tip)
        p3 = (ast_cx + ca * r_tip - nx * w_tip, ast_cy + sa * r_tip - ny * w_tip)
        p4 = (ast_cx - nx * w_base, ast_cy - ny * w_base)
        ast_petals.append(
            f'<path fill="currentColor" d="M {p1[0]:.1f},{p1[1]:.1f} L {p2[0]:.1f},{p2[1]:.1f} '
            f'L {p3[0]:.1f},{p3[1]:.1f} L {p4[0]:.1f},{p4[1]:.1f} Z"/>'
        )
    ast_petals.append(oval_dot(ast_cx, ast_cy, 11.0, 11.0))
    g["*"] = {"adv": 88, "svg": "".join(ast_petals)}

    # ── _ — Underscore (clean architectural sub-baseline rule) ────────────────
    g["_"] = {"adv": 110, "svg": '<path fill="currentColor" d="M 4.0,176.0 L 106.0,176.0 L 106.0,192.5 L 4.0,192.5 Z"/>'}

    # ── [ and ] — Architectural square brackets (y = 16..182, matching parens) ─
    br_top, br_bot = 16.0, 182.0
    lbrack = (
        f"M 16.0,{br_top:.1f} L 59.0,{br_top:.1f} L 57.0,{br_top + 17.5:.1f} L 37.5,{br_top + 17.5:.1f} "
        f"L 37.5,{br_bot - 17.5:.1f} L 57.0,{br_bot - 17.5:.1f} L 59.0,{br_bot:.1f} L 16.0,{br_bot:.1f} Z"
    )
    rbrack = (
        f"M 9.0,{br_top:.1f} L 52.0,{br_top:.1f} L 52.0,{br_bot:.1f} L 9.0,{br_bot:.1f} "
        f"L 11.0,{br_bot - 17.5:.1f} L 30.5,{br_bot - 17.5:.1f} L 30.5,{br_top + 17.5:.1f} L 11.0,{br_top + 17.5:.1f} Z"
    )
    g["["] = {"adv": 68, "svg": f'<path fill="currentColor" d="{lbrack}"/>'}
    g["]"] = {"adv": 68, "svg": f'<path fill="currentColor" d="{rbrack}"/>'}

    # ── { and } — Sculpted calligraphic curly braces (y = 16..182) ────────────
    lbrace = (
        "M 64.0,16.0 L 64.0,33.5 "
        "C 51.0,33.5 46.5,38.0 46.5,51.0 "
        "L 46.5,73.5 "
        "C 46.5,89.0 39.5,95.5 27.5,99.0 "
        "C 39.5,102.5 46.5,109.0 46.5,124.5 "
        "L 46.5,147.0 "
        "C 46.5,160.0 51.0,164.5 64.0,164.5 "
        "L 64.0,182.0 L 58.0,182.0 "
        "C 35.0,182.0 24.5,171.0 24.5,148.5 "
        "L 24.5,125.0 "
        "C 24.5,113.5 19.5,108.5 8.5,108.5 "
        "L 8.5,89.5 "
        "C 19.5,89.5 24.5,84.5 24.5,73.0 "
        "L 24.5,49.5 "
        "C 24.5,27.0 35.0,16.0 58.0,16.0 Z"
    )
    rbrace = (
        "M 10.0,16.0 L 16.0,16.0 "
        "C 39.0,16.0 49.5,27.0 49.5,49.5 "
        "L 49.5,73.0 "
        "C 49.5,84.5 54.5,89.5 65.5,89.5 "
        "L 65.5,108.5 "
        "C 54.5,108.5 49.5,113.5 49.5,125.0 "
        "L 49.5,148.5 "
        "C 49.5,171.0 39.0,182.0 16.0,182.0 "
        "L 10.0,182.0 L 10.0,164.5 "
        "C 23.0,164.5 27.5,160.0 27.5,147.0 "
        "L 27.5,124.5 "
        "C 27.5,109.0 34.5,102.5 46.5,99.0 "
        "C 34.5,95.5 27.5,89.0 27.5,73.5 "
        "L 27.5,51.0 "
        "C 27.5,38.0 23.0,33.5 10.0,33.5 Z"
    )
    g["{"] = {"adv": 74, "svg": f'<path fill="currentColor" d="{lbrace}"/>'}
    g["}"] = {"adv": 74, "svg": f'<path fill="currentColor" d="{rbrace}"/>'}

    # ── \ — Reverse solidus (exact horizontal mirror of /) ────────────────────
    bslash_path = (
        "M 6.0,20.0 L 30.0,20.0 "
        "C 47.0,66.0 71.0,130.0 90.0,176.0 "
        "L 66.0,176.0 "
        "C 47.0,130.0 23.0,66.0 6.0,20.0 Z"
    )
    g["\\"] = {"adv": 96, "svg": f'<path fill="currentColor" d="{bslash_path}"/>'}

    # ── | — Vertical bar (poised architectural rule y = 14..186) ──────────────
    g["|"] = {"adv": 52, "svg": f'<path fill="currentColor" d="{flared_stem(16.5, 14.0, 186.0, 19.0, 2.0, 2.0, 2.0, 2.0)}"/>'}

    # ── ^ — Circumflex / Caret ────────────────────────────────────────────────
    caret_path = "M 49.0,25.0 L 89.0,80.0 L 68.5,80.0 L 49.0,51.0 L 29.5,80.0 L 9.0,80.0 Z"
    g["^"] = {"adv": 98, "svg": f'<path fill="currentColor" d="{caret_path}"/>'}

    # ── ` — Grave accent / Backtick ───────────────────────────────────────────
    grave_path = "M 13.0,24.0 L 35.5,24.0 L 52.0,61.0 L 37.5,61.0 Z"
    g["`"] = {"adv": 64, "svg": f'<path fill="currentColor" d="{grave_path}"/>'}

    # ── ‘ ’ “ ” — Typographic curly quotes (sculpted teardrop harmony) ────────
    def curly_right(cx, cy=40.5, rx=13.4, ry=12.8):
        return (
            f"M {cx:.1f},{cy - ry:.1f} "
            f"C {cx + rx * 0.92:.1f},{cy - ry:.1f} {cx + rx:.1f},{cy - ry * 0.35:.1f} {cx + rx:.1f},{cy + 1.5:.1f} "
            f"C {cx + rx:.1f},{cy + 18.0:.1f} {cx + 5.5:.1f},{cy + 29.5:.1f} {cx - 9.0:.1f},{cy + 35.0:.1f} "
            f"L {cx - 14.5:.1f},{cy + 25.0:.1f} "
            f"C {cx - 4.0:.1f},{cy + 21.5:.1f} {cx + 1.5:.1f},{cy + 16.5:.1f} {cx + 2.0:.1f},{cy + 11.5:.1f} "
            f"C {cx + 0.5:.1f},{cy + 12.0:.1f} {cx - 1.0:.1f},{cy + ry:.1f} {cx - 2.0:.1f},{cy + ry:.1f} "
            f"C {cx - rx:.1f},{cy + ry:.1f} {cx - rx:.1f},{cy + ry * 0.35:.1f} {cx - rx:.1f},{cy:.1f} "
            f"C {cx - rx:.1f},{cy - ry * 0.65:.1f} {cx - rx * 0.72:.1f},{cy - ry:.1f} {cx:.1f},{cy - ry:.1f} Z"
        )

    def curly_left(cx, cy=61.5, rx=13.4, ry=12.8):
        return (
            f"M {cx:.1f},{cy + ry:.1f} "
            f"C {cx - rx * 0.92:.1f},{cy + ry:.1f} {cx - rx:.1f},{cy + ry * 0.35:.1f} {cx - rx:.1f},{cy - 1.5:.1f} "
            f"C {cx - rx:.1f},{cy - 18.0:.1f} {cx - 5.5:.1f},{cy - 29.5:.1f} {cx + 9.0:.1f},{cy - 35.0:.1f} "
            f"L {cx + 14.5:.1f},{cy - 25.0:.1f} "
            f"C {cx + 4.0:.1f},{cy - 21.5:.1f} {cx - 1.5:.1f},{cy - 16.5:.1f} {cx - 2.0:.1f},{cy - 11.5:.1f} "
            f"C {cx - 0.5:.1f},{cy - 12.0:.1f} {cx + 1.0:.1f},{cy - ry:.1f} {cx + 2.0:.1f},{cy - ry:.1f} "
            f"C {cx + rx:.1f},{cy - ry:.1f} {cx + rx:.1f},{cy - ry * 0.35:.1f} {cx + rx:.1f},{cy:.1f} "
            f"C {cx + rx:.1f},{cy + ry * 0.65:.1f} {cx + rx * 0.72:.1f},{cy + ry:.1f} {cx:.1f},{cy + ry:.1f} Z"
        )

    g["‘"] = {"adv": 46, "svg": f'<path fill="currentColor" d="{curly_left(22.0)}"/>'}
    g["’"] = {"adv": 46, "svg": f'<path fill="currentColor" d="{curly_right(24.0)}"/>'}
    g["“"] = {
        "adv": 82,
        "svg": f'<path fill="currentColor" d="{curly_left(22.0)}"/><path fill="currentColor" d="{curly_left(56.0)}"/>',
    }
    g["”"] = {
        "adv": 82,
        "svg": f'<path fill="currentColor" d="{curly_right(25.0)}"/><path fill="currentColor" d="{curly_right(59.0)}"/>',
    }

    # ── … — Horizontal Ellipsis ───────────────────────────────────────────────
    g["…"] = {
        "adv": 134,
        "svg": (
            oval_dot(25.0, y1 - 13.8, 14.6, 13.8)
            + oval_dot(67.0, y1 - 13.8, 14.6, 13.8)
            + oval_dot(109.0, y1 - 13.8, 14.6, 13.8)
        ),
    }

    # ── • and · — Bullet & Middle Dot (centered on optical equator y = 104) ──
    g["•"] = {"adv": 72, "svg": oval_dot(36.0, op_y, 22.0, 21.0)}
    g["·"] = {"adv": 52, "svg": oval_dot(26.0, op_y, 14.6, 13.8)}

    return g
