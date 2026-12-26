"""Arketype Display Typeface — Uppercase (A–Z) and Lowercase (a–z) Glyph Geometry."""


def flared_stem(x0, y0, y1, w_mid, fl_bl=5.5, fl_br=5.5, fl_tl=None, fl_tr=None):
    ftl = fl_bl if fl_tl is None else fl_tl
    ftr = fl_br if fl_tr is None else fl_tr
    h = y1 - y0
    ym = (y0 + y1) * 0.5
    c_t = min(22.0, h * 0.24)
    c_m = min(20.0, h * 0.20)
    xL, xR = x0, x0 + w_mid
    return (
        f"M {xL - ftl:.1f},{y0:.1f} L {xR + ftr:.1f},{y0:.1f} "
        f"C {xR + ftr * 0.25:.1f},{y0 + c_t:.1f} {xR:.1f},{ym - c_m:.1f} {xR:.1f},{ym:.1f} "
        f"C {xR:.1f},{ym + c_m:.1f} {xR + fl_br * 0.25:.1f},{y1 - c_t:.1f} {xR + fl_br:.1f},{y1:.1f} "
        f"L {xL - fl_bl:.1f},{y1:.1f} "
        f"C {xL - fl_bl * 0.25:.1f},{y1 - c_t:.1f} {xL:.1f},{ym + c_m:.1f} {xL:.1f},{ym:.1f} "
        f"C {xL:.1f},{ym - c_m:.1f} {xL - ftl * 0.25:.1f},{y0 + c_t:.1f} {xL - ftl:.1f},{y0:.1f} Z"
    )


def bowl_oval(stem_edge_x, outer_x, yx, y1, wb, w_bowl, ov, side="right"):
    ym = (yx + y1) * 0.5
    xh = y1 - yx
    if side == "right":
        s_in = stem_edge_x - 1.5
        s_join = stem_edge_x - 8.0
        b_w = outer_x - s_in
        cx = s_in + b_w * 0.48
        in_r = outer_x - w_bowl
        in_cx = (s_in + in_r) * 0.5 + 1.0
        return (
            f"M {s_join:.1f},{yx + 16:.1f} "
            f"C {stem_edge_x + 5:.1f},{yx + 2:.1f} {cx - b_w * 0.24:.1f},{yx - ov:.1f} {cx:.1f},{yx - ov:.1f} "
            f"C {outer_x - b_w * 0.14:.1f},{yx - ov:.1f} {outer_x:.1f},{yx + xh * 0.21:.1f} {outer_x:.1f},{ym:.1f} "
            f"C {outer_x:.1f},{y1 - xh * 0.21:.1f} {outer_x - b_w * 0.14:.1f},{y1 + ov:.1f} {cx:.1f},{y1 + ov:.1f} "
            f"C {cx - b_w * 0.24:.1f},{y1 + ov:.1f} {stem_edge_x + 5:.1f},{y1 - 2:.1f} {s_join:.1f},{y1 - 16:.1f} Z "
            f"M {in_cx:.1f},{yx + wb - 1.0:.1f} "
            f"C {s_in + 7:.1f},{yx + wb - 1.0:.1f} {s_in:.1f},{yx + xh * 0.28:.1f} {s_in:.1f},{ym:.1f} "
            f"C {s_in:.1f},{y1 - xh * 0.28:.1f} {s_in + 7:.1f},{y1 - wb + 1.0:.1f} {in_cx:.1f},{y1 - wb + 1.0:.1f} "
            f"C {in_r - 5:.1f},{y1 - wb + 1.0:.1f} {in_r:.1f},{y1 - xh * 0.27:.1f} {in_r:.1f},{ym:.1f} "
            f"C {in_r:.1f},{yx + xh * 0.27:.1f} {in_r - 5:.1f},{yx + wb - 1.0:.1f} {in_cx:.1f},{yx + wb - 1.0:.1f} Z"
        )
    s_in = stem_edge_x + 1.5
    s_join = stem_edge_x + 8.0
    b_w = s_in - outer_x
    cx = s_in - b_w * 0.48
    in_l = outer_x + w_bowl
    in_cx = (s_in + in_l) * 0.5 - 1.0
    return (
        f"M {s_join:.1f},{yx + 16:.1f} "
        f"C {stem_edge_x - 5:.1f},{yx + 2:.1f} {cx + b_w * 0.24:.1f},{yx - ov:.1f} {cx:.1f},{yx - ov:.1f} "
        f"C {outer_x + b_w * 0.14:.1f},{yx - ov:.1f} {outer_x:.1f},{yx + xh * 0.21:.1f} {outer_x:.1f},{ym:.1f} "
        f"C {outer_x:.1f},{y1 - xh * 0.21:.1f} {outer_x + b_w * 0.14:.1f},{y1 + ov:.1f} {cx:.1f},{y1 + ov:.1f} "
        f"C {cx + b_w * 0.24:.1f},{y1 + ov:.1f} {stem_edge_x - 5:.1f},{y1 - 2:.1f} {s_join:.1f},{y1 - 16:.1f} Z "
        f"M {in_cx:.1f},{yx + wb - 1.0:.1f} "
        f"C {s_in - 7:.1f},{yx + wb - 1.0:.1f} {s_in:.1f},{yx + xh * 0.28:.1f} {s_in:.1f},{ym:.1f} "
        f"C {s_in:.1f},{y1 - xh * 0.28:.1f} {s_in - 7:.1f},{y1 - wb + 1.0:.1f} {in_cx:.1f},{y1 - wb + 1.0:.1f} "
        f"C {in_l + 5:.1f},{y1 - wb + 1.0:.1f} {in_l:.1f},{y1 - xh * 0.27:.1f} {in_l:.1f},{ym:.1f} "
        f"C {in_l:.1f},{yx + xh * 0.27:.1f} {in_l + 5:.1f},{yx + wb - 1.0:.1f} {in_cx:.1f},{yx + wb - 1.0:.1f} Z"
    )


def arch_shoulder(x_stem_r, x_next_l, yx, y1, ws, wb, fl, ov):
    """Smooth humanist arch connecting a left stem (right edge x_stem_r) over to a right stem (left edge x_next_l)."""
    x_next_r = x_next_l + ws
    peak_x = (x_stem_r + x_next_r) * 0.5 - 2.0
    in_cx = (x_stem_r + x_next_l) * 0.5
    return (
        f"M {x_stem_r - 7:.1f},{yx + 22:.1f} "
        f"C {x_stem_r + 3:.1f},{yx + 3:.1f} {peak_x - 16:.1f},{yx - ov:.1f} {peak_x:.1f},{yx - ov:.1f} "
        f"C {x_next_r - 12:.1f},{yx - ov:.1f} {x_next_r:.1f},{yx + 13:.1f} {x_next_r:.1f},{yx + 34:.1f} "
        f"L {x_next_r:.1f},{y1 - 24:.1f} "
        f"C {x_next_r:.1f},{y1 - 12:.1f} {x_next_r + fl * 0.3:.1f},{y1 - 4:.1f} {x_next_r + fl:.1f},{y1:.1f} "
        f"L {x_next_l - fl * 0.7:.1f},{y1:.1f} "
        f"C {x_next_l - fl * 0.2:.1f},{y1 - 10:.1f} {x_next_l:.1f},{y1 - 20:.1f} {x_next_l:.1f},{y1 - 30:.1f} "
        f"L {x_next_l:.1f},{yx + 35:.1f} "
        f"C {x_next_l:.1f},{yx + wb + 4:.1f} {in_cx + 12:.1f},{yx + wb - 1:.1f} {in_cx:.1f},{yx + wb - 1:.1f} "
        f"C {x_stem_r + 7:.1f},{yx + wb - 1:.1f} {x_stem_r:.1f},{yx + wb + 10:.1f} {x_stem_r - 2:.1f},{yx + 44:.1f} Z"
    )


def build_uppercase_alphabet():
    y0, y1 = 28.0, 164.0
    ym = (y0 + y1) * 0.5
    ws = 28.5     # vertical stem weight
    hb = 19.5     # horizontal bar weight
    wb = 29.0     # outer bowl belly weight
    fl = 5.5      # subtle lapidary stem flare
    arch = 7.0    # subtle vaulted crossbar lift
    ov = 2.8      # optical overshoot on round curves
    g = {}

    # ── A — Architectural Portal Arch (40% vaulted crossbar) ──────────────────
    g["A"] = {
        "adv": 136,
        "svg": (
            '<path fill="currentColor" fill-rule="evenodd" d="'
            'M 69.0,24.5 '
            'C 105.0,24.5 124.5,48.0 125.2,84.5 '
            'L 126.2,135.0 '
            'C 126.6,147.0 127.6,156.5 129.5,164.0 '
            'L 94.0,164.0 L 94.2,128.5 '
            'Q 69.0,119.5 43.8,128.5 '
            'L 44.0,164.0 L 8.5,164.0 '
            'C 10.4,156.5 11.4,147.0 11.8,135.0 '
            'L 12.8,84.5 '
            'C 13.5,48.0 33.0,24.5 69.0,24.5 Z '
            'M 69.0,49.0 '
            'C 51.8,49.0 44.2,63.5 44.0,85.5 '
            'L 43.8,107.2 '
            'Q 69.0,100.8 94.2,107.2 '
            'L 94.0,85.5 '
            'C 93.8,63.5 86.2,49.0 69.0,49.0 Z"/>'
        ),
    }

    # ── B — Flared stem + two balanced bell bowls (upper slightly narrower) ───
    bx = 10.0 + fl
    b_top_r = bx + 97.0
    b_bot_r = bx + 105.0
    b_mid = 92.0
    b_top_bowl = (
        f"M {bx + 2:.1f},{y0:.1f} L {bx + 54:.1f},{y0:.1f} "
        f"C {b_top_r - 10:.1f},{y0:.1f} {b_top_r:.1f},{y0 + 13:.1f} {b_top_r:.1f},{(y0 + b_mid) * 0.5:.1f} "
        f"C {b_top_r:.1f},{b_mid - 11:.1f} {b_top_r - 10:.1f},{b_mid + 3:.1f} {bx + 54:.1f},{b_mid + 3:.1f} "
        f"L {bx + ws - 4:.1f},{b_mid + 3:.1f} L {bx + ws - 4:.1f},{b_mid - 14:.1f} L {bx + 50:.1f},{b_mid - 14:.1f} "
        f"C {b_top_r - 27:.1f},{b_mid - 14:.1f} {b_top_r - 27:.1f},{b_mid - 20:.1f} {b_top_r - 27:.1f},{(y0 + b_mid) * 0.5:.1f} "
        f"C {b_top_r - 27:.1f},{y0 + hb + 5:.1f} {b_top_r - 27:.1f},{y0 + hb - 1:.1f} {bx + 50:.1f},{y0 + hb - 1:.1f} "
        f"L {bx + 4:.1f},{y0 + hb - 1:.1f} Z"
    )
    b_bot_bowl = (
        f"M {bx + ws - 4:.1f},{b_mid - 10:.1f} L {bx + 56:.1f},{b_mid - 10:.1f} "
        f"C {b_bot_r - 11:.1f},{b_mid - 10:.1f} {b_bot_r:.1f},{b_mid + 8:.1f} {b_bot_r:.1f},{(b_mid + y1) * 0.5:.1f} "
        f"C {b_bot_r:.1f},{y1 - 15:.1f} {b_bot_r - 11:.1f},{y1:.1f} {bx + 56:.1f},{y1:.1f} "
        f"L {bx + 2:.1f},{y1:.1f} L {bx + 2:.1f},{y1 - hb:.1f} L {bx + 52:.1f},{y1 - hb:.1f} "
        f"C {b_bot_r - 28:.1f},{y1 - hb:.1f} {b_bot_r - 28:.1f},{y1 - hb - 8:.1f} {b_bot_r - 28:.1f},{(b_mid + y1) * 0.5:.1f} "
        f"C {b_bot_r - 28:.1f},{b_mid + 12:.1f} {b_bot_r - 28:.1f},{b_mid + 6:.1f} {bx + 52:.1f},{b_mid + 6:.1f} "
        f"L {bx + ws - 4:.1f},{b_mid + 6:.1f} Z"
    )
    g["B"] = {
        "adv": int(b_bot_r + 10),
        "svg": (
            f'<path fill="currentColor" d="{flared_stem(bx, y0, y1, ws, fl, 0, fl, 0)}"/>'
            f'<path fill="currentColor" d="{b_top_bowl}"/>'
            f'<path fill="currentColor" d="{b_bot_bowl}"/>'
        ),
    }

    # ── C — Generous modulated humanist arch bowl (visual 114u) ───────────────
    cx0 = 8.0
    c_w = 114.0
    c_mid_x = cx0 + c_w * 0.54
    c_path = (
        f"M {cx0 + c_w:.1f},{y0 + 21:.1f} "
        f"C {cx0 + c_w - 11:.1f},{y0 + 4:.1f} {c_mid_x + 19:.1f},{y0 - ov:.1f} {c_mid_x:.1f},{y0 - ov:.1f} "
        f"C {cx0 + 20:.1f},{y0 - ov:.1f} {cx0:.1f},{y0 + 24:.1f} {cx0:.1f},{ym:.1f} "
        f"C {cx0:.1f},{y1 - 24:.1f} {cx0 + 20:.1f},{y1 + ov:.1f} {c_mid_x:.1f},{y1 + ov:.1f} "
        f"C {c_mid_x + 21:.1f},{y1 + ov:.1f} {cx0 + c_w - 9:.1f},{y1 - 4:.1f} {cx0 + c_w:.1f},{y1 - 21:.1f} "
        f"L {cx0 + c_w - 17:.1f},{y1 - 35:.1f} "
        f"C {cx0 + c_w - 24:.1f},{y1 - 23:.1f} {c_mid_x + 12:.1f},{y1 - hb:.1f} {c_mid_x + 1:.1f},{y1 - hb:.1f} "
        f"C {cx0 + wb + 8:.1f},{y1 - hb:.1f} {cx0 + wb:.1f},{y1 - 32:.1f} {cx0 + wb:.1f},{ym:.1f} "
        f"C {cx0 + wb:.1f},{y0 + 32:.1f} {cx0 + wb + 8:.1f},{y0 + hb:.1f} {c_mid_x + 1:.1f},{y0 + hb:.1f} "
        f"C {c_mid_x + 12:.1f},{y0 + hb:.1f} {cx0 + c_w - 24:.1f},{y0 + 23:.1f} {cx0 + c_w - 17:.1f},{y0 + 35:.1f} Z"
    )
    g["C"] = {"adv": int(cx0 + c_w + 8), "svg": f'<path fill="currentColor" d="{c_path}"/>'}

    # ── D — Balanced trimmed D (112u wide) ────────────────────────────────────
    dx = 10.0 + fl
    d_outer_r = dx + 106.0
    d_inner_r = d_outer_r - wb
    d_curve = (
        f"M {dx + 2:.1f},{y0:.1f} L {dx + 44:.1f},{y0:.1f} "
        f"C {d_outer_r - 11:.1f},{y0:.1f} {d_outer_r:.1f},{y0 + 24:.1f} {d_outer_r:.1f},{ym:.1f} "
        f"C {d_outer_r:.1f},{y1 - 24:.1f} {d_outer_r - 11:.1f},{y1:.1f} {dx + 44:.1f},{y1:.1f} "
        f"L {dx + 2:.1f},{y1:.1f} L {dx + 2:.1f},{y1 - hb:.1f} L {dx + 43:.1f},{y1 - hb:.1f} "
        f"C {d_inner_r:.1f},{y1 - hb:.1f} {d_inner_r:.1f},{y1 - hb - 14:.1f} {d_inner_r:.1f},{ym:.1f} "
        f"C {d_inner_r:.1f},{y0 + hb + 14:.1f} {d_inner_r:.1f},{y0 + hb:.1f} {dx + 43:.1f},{y0 + hb:.1f} "
        f"L {dx + 4:.1f},{y0 + hb:.1f} Z"
    )
    g["D"] = {
        "adv": int(d_outer_r + 10),
        "svg": f'<path fill="currentColor" d="{flared_stem(dx, y0, y1, ws, fl, 0, fl, 0)}"/><path fill="currentColor" d="{d_curve}"/>',
    }

    # ── E — Flared spine + clean tapered arms + vaulted middle bar ────────────
    ex = 10.0 + fl
    e_w = 102.0
    e_mid_w = 88.0
    y_mid_e = 94.0
    arm_top = f"M {ex + 4:.1f},{y0:.1f} L {ex + e_w:.1f},{y0:.1f} L {ex + e_w - 3.5:.1f},{y0 + hb:.1f} L {ex + 4:.1f},{y0 + hb:.1f} Z"
    arm_bot = f"M {ex + 4:.1f},{y1:.1f} L {ex + e_w + 4:.1f},{y1:.1f} L {ex + e_w + 0.5:.1f},{y1 - hb:.1f} L {ex + 4:.1f},{y1 - hb:.1f} Z"
    arm_mid = (
        f"M {ex + ws - 4:.1f},{y_mid_e - hb * 0.45:.1f} "
        f"Q {ex + ws + (e_mid_w - ws) * 0.5:.1f},{y_mid_e - hb * 0.45 - arch:.1f} {ex + e_mid_w:.1f},{y_mid_e - hb * 0.42:.1f} "
        f"L {ex + e_mid_w - 3:.1f},{y_mid_e + hb * 0.55:.1f} "
        f"Q {ex + ws + (e_mid_w - ws) * 0.5:.1f},{y_mid_e + hb * 0.55 - arch:.1f} {ex + ws - 4:.1f},{y_mid_e + hb * 0.52:.1f} Z"
    )
    g["E"] = {
        "adv": int(ex + e_w + 10),
        "svg": (
            f'<path fill="currentColor" d="{flared_stem(ex, y0, y1, ws, fl, fl * 0.35, fl, 0)}"/>'
            f'<path fill="currentColor" d="{arm_top}"/><path fill="currentColor" d="{arm_mid}"/><path fill="currentColor" d="{arm_bot}"/>'
        ),
    }

    # ── F — Sibling of E (flared spine + top arm + vaulted middle bar) ────────
    fx = 10.0 + fl
    f_w = 98.0
    f_mid_w = 84.0
    f_top = f"M {fx + 4:.1f},{y0:.1f} L {fx + f_w:.1f},{y0:.1f} L {fx + f_w - 3.5:.1f},{y0 + hb:.1f} L {fx + 4:.1f},{y0 + hb:.1f} Z"
    f_mid = (
        f"M {fx + ws - 4:.1f},{96.0 - hb * 0.45:.1f} "
        f"Q {fx + ws + (f_mid_w - ws) * 0.5:.1f},{96.0 - hb * 0.45 - arch:.1f} {fx + f_mid_w:.1f},{96.0 - hb * 0.42:.1f} "
        f"L {fx + f_mid_w - 3:.1f},{96.0 + hb * 0.55:.1f} "
        f"Q {fx + ws + (f_mid_w - ws) * 0.5:.1f},{96.0 + hb * 0.55 - arch:.1f} {fx + ws - 4:.1f},{96.0 + hb * 0.52:.1f} Z"
    )
    g["F"] = {
        "adv": int(fx + f_w + 6),
        "svg": f'<path fill="currentColor" d="{flared_stem(fx, y0, y1, ws, fl, fl, fl, 0)}"/><path fill="currentColor" d="{f_top}"/><path fill="currentColor" d="{f_mid}"/>',
    }

    # ── G — Humanist C bowl + clean architectural crossbar & flared spur ──────
    gx0 = 8.0
    g_w = 118.0
    g_mid_x = gx0 + g_w * 0.52
    g_r = gx0 + g_w
    g_stem_x = g_r - ws
    g_path = (
        f"M {g_r - 2:.1f},{y0 + 21:.1f} "
        f"C {g_r - 13:.1f},{y0 + 4:.1f} {g_mid_x + 21:.1f},{y0 - ov:.1f} {g_mid_x:.1f},{y0 - ov:.1f} "
        f"C {gx0 + 20:.1f},{y0 - ov:.1f} {gx0:.1f},{y0 + 24:.1f} {gx0:.1f},{ym:.1f} "
        f"C {gx0:.1f},{y1 - 24:.1f} {gx0 + 20:.1f},{y1 + ov:.1f} {g_mid_x + 2:.1f},{y1 + ov:.1f} "
        f"C {g_mid_x + 24:.1f},{y1 + ov:.1f} {g_stem_x + 6:.1f},{y1 - 4:.1f} {g_stem_x + 12:.1f},{y1 - 12:.1f} "
        f"L {g_stem_x + 12:.1f},{y1 - 28:.1f} "
        f"C {g_stem_x + 2:.1f},{y1 - 22:.1f} {g_mid_x + 12:.1f},{y1 - hb:.1f} {g_mid_x + 2:.1f},{y1 - hb:.1f} "
        f"C {gx0 + wb + 8:.1f},{y1 - hb:.1f} {gx0 + wb:.1f},{y1 - 32:.1f} {gx0 + wb:.1f},{ym:.1f} "
        f"C {gx0 + wb:.1f},{y0 + 32:.1f} {gx0 + wb + 8:.1f},{y0 + hb:.1f} {g_mid_x + 1:.1f},{y0 + hb:.1f} "
        f"C {g_mid_x + 12:.1f},{y0 + hb:.1f} {g_r - 26:.1f},{y0 + 23:.1f} {g_r - 19:.1f},{y0 + 35:.1f} Z"
    )
    g_spur = flared_stem(g_stem_x, 96.0, y1, ws, fl * 0.15, fl * 0.35, 0, fl * 0.25)
    g_shelf = f"M {g_mid_x + 4:.1f},94.0 L {g_r + fl * 0.25:.1f},94.0 L {g_r:.1f},112.5 L {g_mid_x + 7:.1f},112.5 Z"
    g["G"] = {
        "adv": int(g_r + 10),
        "svg": f'<path fill="currentColor" d="{g_path}"/><path fill="currentColor" d="{g_spur}"/><path fill="currentColor" d="{g_shelf}"/>',
    }

    # ── H — Two flared columns + subtle vaulted crossbar (118u wide) ──────────
    hx1 = 10.0 + fl
    hx2 = hx1 + 78.0
    h_bar = (
        f"M {hx1 + ws - 4:.1f},{93.0 - hb * 0.45:.1f} "
        f"Q {(hx1 + ws + hx2) * 0.5:.1f},{93.0 - hb * 0.45 - arch * 0.85:.1f} {hx2 + 4:.1f},{93.0 - hb * 0.45:.1f} "
        f"L {hx2 + 4:.1f},{93.0 + hb * 0.55:.1f} "
        f"Q {(hx1 + ws + hx2) * 0.5:.1f},{93.0 + hb * 0.55 - arch * 0.85:.1f} {hx1 + ws - 4:.1f},{93.0 + hb * 0.55:.1f} Z"
    )
    g["H"] = {
        "adv": int(hx2 + ws + 10 + fl),
        "svg": (
            f'<path fill="currentColor" d="{flared_stem(hx1, y0, y1, ws, fl, fl, fl, fl)}"/>'
            f'<path fill="currentColor" d="{flared_stem(hx2, y0, y1, ws, fl, fl, fl, fl)}"/>'
            f'<path fill="currentColor" d="{h_bar}"/>'
        ),
    }

    # ── I — Barred architectural column (paired with curved-tail lowercase l) ─
    ib_w = 78.0
    ib_cx = 8.0 + ib_w * 0.5
    ib_hb = 19.0
    ib_top = f"M 8.0,{y0:.1f} L {8.0 + ib_w:.1f},{y0:.1f} L {8.0 + ib_w - 3.0:.1f},{y0 + ib_hb:.1f} L 11.0,{y0 + ib_hb:.1f} Z"
    ib_bot = f"M 11.0,{y1 - ib_hb:.1f} L {8.0 + ib_w - 3.0:.1f},{y1 - ib_hb:.1f} L {8.0 + ib_w:.1f},{y1:.1f} L 8.0,{y1:.1f} Z"
    g["I"] = {
        "adv": int(ib_w + 16),
        "svg": (
            f'<path fill="currentColor" d="{flared_stem(ib_cx - ws * 0.5, y0, y1, ws, 0, 0, 0, 0)}"/>'
            f'<path fill="currentColor" d="{ib_top}"/>'
            f'<path fill="currentColor" d="{ib_bot}"/>'
        ),
    }

    # ── J — Flared right stem sweeping into a poised rounded bell hook ────────
    jx_r = 78.0
    jx_l = jx_r - ws
    j_path = (
        f"M {jx_l - fl:.1f},{y0:.1f} L {jx_r + fl:.1f},{y0:.1f} "
        f"C {jx_r + fl * 0.25:.1f},{y0 + 20:.1f} {jx_r:.1f},{y0 + 44:.1f} {jx_r:.1f},{y0 + 62:.1f} "
        f"L {jx_r:.1f},{y1 - 44:.1f} "
        f"C {jx_r:.1f},{y1 - 12:.1f} {jx_r - 16:.1f},{y1 + ov:.1f} {jx_r - 42:.1f},{y1 + ov:.1f} "
        f"C {jx_r - 58:.1f},{y1 + ov:.1f} {jx_r - 68:.1f},{y1 - 5:.1f} {jx_r - 72:.1f},{y1 - 12:.1f} "
        f"L {jx_r - 62:.1f},{y1 - 31:.1f} "
        f"C {jx_r - 56:.1f},{y1 - 24:.1f} {jx_r - 48:.1f},{y1 - hb + 1:.1f} {jx_r - 40:.1f},{y1 - hb + 1:.1f} "
        f"C {jx_l - 2:.1f},{y1 - hb + 1:.1f} {jx_l:.1f},{y1 - 26:.1f} {jx_l:.1f},{y1 - 44:.1f} "
        f"L {jx_l:.1f},{y0 + 62:.1f} "
        f"C {jx_l:.1f},{y0 + 44:.1f} {jx_l - fl * 0.25:.1f},{y0 + 20:.1f} {jx_l - fl:.1f},{y0:.1f} Z"
    )
    g["J"] = {"adv": int(jx_r + 12 + fl), "svg": f'<path fill="currentColor" d="{j_path}"/>'}

    # ── K — Flared stem with unified diagonal junction ────────────────────────
    kx = 10.0 + fl
    k_top_r = kx + 100.0
    k_bot_r = kx + 108.0
    k_upper = (
        f"M {kx + ws - 10:.1f},85.0 "
        f"C {kx + ws + 16:.1f},64.0 {k_top_r - 36:.1f},44.0 {k_top_r - 25:.1f},{y0:.1f} "
        f"L {k_top_r + 6:.1f},{y0:.1f} "
        f"C {k_top_r - 12:.1f},50.0 {kx + ws + 24:.1f},82.0 {kx + ws - 6:.1f},111.0 Z"
    )
    k_lower = (
        f"M {kx + ws - 6:.1f},94.0 "
        f"L {kx + ws + 16:.1f},81.0 "
        f"C {kx + ws + 36:.1f},106.0 {k_bot_r - 14:.1f},141.0 {k_bot_r:.1f},{y1:.1f} "
        f"L {k_bot_r - (ws + 8):.1f},{y1:.1f} "
        f"C {k_bot_r - (ws + 20):.1f},141.0 {kx + ws + 16:.1f},114.0 {kx + ws - 6:.1f},103.0 Z"
    )
    g["K"] = {
        "adv": int(k_bot_r + 6),
        "svg": (
            f'<path fill="currentColor" d="{flared_stem(kx, y0, y1, ws, fl, fl, fl, fl)}"/>'
            f'<path fill="currentColor" d="{k_upper}"/>'
            f'<path fill="currentColor" d="{k_lower}"/>'
        ),
    }

    # ── L — Flared vertical stem + crisp tapered base arm ─────────────────────
    lx = 10.0 + fl
    l_w = 96.0
    l_bot = f"M {lx + 4:.1f},{y1:.1f} L {lx + l_w:.1f},{y1:.1f} L {lx + l_w - 4.0:.1f},{y1 - hb:.1f} L {lx + 4:.1f},{y1 - hb:.1f} Z"
    g["L"] = {
        "adv": int(lx + l_w + 6),
        "svg": f'<path fill="currentColor" d="{flared_stem(lx, y0, y1, ws, fl, fl * 0.35, fl, fl)}"/><path fill="currentColor" d="{l_bot}"/>',
    }

    # ── M — Two proud flared pillars + crisp architectural V center (138u) ────
    mx1 = 10.0 + fl
    m_span = 128.0
    mx2 = mx1 + m_span - ws
    m_cx = (mx1 + mx2 + ws) * 0.5
    m_v = (
        f"M {mx1 + 4:.1f},{y0:.1f} L {mx1 + ws + 8:.1f},{y0:.1f} "
        f"L {m_cx:.1f},{y1 - 48:.1f} "
        f"L {mx2 - 8:.1f},{y0:.1f} L {mx2 + ws - 4:.1f},{y0:.1f} "
        f"L {mx2 + ws - 6:.1f},{y0 + 38:.1f} "
        f"L {m_cx + 10:.1f},{y1 - 16:.1f} L {m_cx - 10:.1f},{y1 - 16:.1f} "
        f"L {mx1 + 6:.1f},{y0 + 38:.1f} Z"
    )
    g["M"] = {
        "adv": int(mx2 + ws + 10 + fl),
        "svg": (
            f'<path fill="currentColor" d="{flared_stem(mx1, y0, y1, ws * 0.92, fl, fl, fl, 0)}"/>'
            f'<path fill="currentColor" d="{flared_stem(mx2 + ws * 0.08, y0, y1, ws * 0.92, fl, fl, 0, fl)}"/>'
            f'<path fill="currentColor" d="{m_v}"/>'
        ),
    }

    # ── N — Two flared pillars + crisp sweeping diagonal (116u wide) ──────────
    nx1 = 10.0 + fl
    nx2 = nx1 + 78.0
    n_diag = (
        f"M {nx1 + 2:.1f},{y0:.1f} L {nx1 + ws + 2:.1f},{y0:.1f} "
        f"L {nx2 + ws - 2:.1f},{y1:.1f} L {nx2 - 2:.1f},{y1:.1f} Z"
    )
    g["N"] = {
        "adv": int(nx2 + ws + 10 + fl),
        "svg": (
            f'<path fill="currentColor" d="{flared_stem(nx1, y0, y1, ws * 0.92, fl, fl, fl, 0)}"/>'
            f'<path fill="currentColor" d="{flared_stem(nx2 + ws * 0.08, y0, y1, ws * 0.92, 0, fl, fl, fl)}"/>'
            f'<path fill="currentColor" d="{n_diag}"/>'
        ),
    }

    # ── O — Modulated humanist oval (120u wide, sibling of C/D/A) ─────────────
    ox = 8.0
    ow = 120.0
    ocx = ox + ow * 0.5
    o_in_l = ox + wb
    o_in_r = ox + ow - wb
    o_path = (
        f"M {ocx:.1f},{y0 - ov:.1f} "
        f"C {ox + ow - 16:.1f},{y0 - ov:.1f} {ox + ow:.1f},{y0 + 24:.1f} {ox + ow:.1f},{ym:.1f} "
        f"C {ox + ow:.1f},{y1 - 24:.1f} {ox + ow - 16:.1f},{y1 + ov:.1f} {ocx:.1f},{y1 + ov:.1f} "
        f"C {ox + 16:.1f},{y1 + ov:.1f} {ox:.1f},{y1 - 24:.1f} {ox:.1f},{ym:.1f} "
        f"C {ox:.1f},{y0 + 24:.1f} {ox + 16:.1f},{y0 - ov:.1f} {ocx:.1f},{y0 - ov:.1f} Z "
        f"M {ocx:.1f},{y0 + hb:.1f} "
        f"C {o_in_l + 9:.1f},{y0 + hb:.1f} {o_in_l:.1f},{y0 + 34:.1f} {o_in_l:.1f},{ym:.1f} "
        f"C {o_in_l:.1f},{y1 - 34:.1f} {o_in_l + 9:.1f},{y1 - hb:.1f} {ocx:.1f},{y1 - hb:.1f} "
        f"C {o_in_r - 9:.1f},{y1 - hb:.1f} {o_in_r:.1f},{y1 - 34:.1f} {o_in_r:.1f},{ym:.1f} "
        f"C {o_in_r:.1f},{y0 + 34:.1f} {o_in_r - 9:.1f},{y0 + hb:.1f} {ocx:.1f},{y0 + hb:.1f} Z"
    )
    g["O"] = {"adv": int(ox + ow + 8), "svg": f'<path fill="currentColor" fill-rule="evenodd" d="{o_path}"/>'}

    # ── P — Balanced P (108u wide) ────────────────────────────────────────────
    px = 10.0 + fl
    p_bow_x = px + 102.0
    p_bot_y = 109.0
    p_mid_y = (y0 + p_bot_y) * 0.5
    p_bowl = (
        f"M {px + 2:.1f},{y0:.1f} L {px + 55:.1f},{y0:.1f} "
        f"C {p_bow_x - 10:.1f},{y0:.1f} {p_bow_x:.1f},{y0 + 16:.1f} {p_bow_x:.1f},{p_mid_y:.1f} "
        f"C {p_bow_x:.1f},{p_bot_y - 16:.1f} {p_bow_x - 11:.1f},{p_bot_y:.1f} {px + 53:.1f},{p_bot_y:.1f} "
        f"L {px + ws - 4:.1f},{p_bot_y:.1f} L {px + ws - 4:.1f},{p_bot_y - hb:.1f} L {px + 50:.1f},{p_bot_y - hb:.1f} "
        f"C {p_bow_x - wb:.1f},{p_bot_y - hb:.1f} {p_bow_x - wb:.1f},{p_bot_y - hb - 8:.1f} {p_bow_x - wb:.1f},{p_mid_y:.1f} "
        f"C {p_bow_x - wb:.1f},{y0 + hb + 8:.1f} {p_bow_x - wb:.1f},{y0 + hb:.1f} {px + 50:.1f},{y0 + hb:.1f} "
        f"L {px + 4:.1f},{y0 + hb:.1f} Z"
    )
    g["P"] = {
        "adv": int(p_bow_x + 9),
        "svg": f'<path fill="currentColor" d="{flared_stem(px, y0, y1, ws, fl, fl, fl, 0)}"/><path fill="currentColor" d="{p_bowl}"/>',
    }

    # ── Q — O oval + sweeping concave bell tail ───────────────────────────────
    q_tail = (
        f"M {ocx + 10:.1f},{y1 - 36:.1f} "
        f"C {ocx + 28:.1f},{y1 - 24:.1f} {ox + ow - 4:.1f},{y1 - 4:.1f} {ox + ow + 11:.1f},{y1 + 14:.1f} "
        f"L {ox + ow - 14:.1f},{y1 + 18:.1f} "
        f"C {ox + ow - 26:.1f},{y1 + 4:.1f} {ocx + 12:.1f},{y1 - 12:.1f} {ocx - 4:.1f},{y1 - 22:.1f} Z"
    )
    g["Q"] = {
        "adv": int(ox + ow + 12),
        "svg": f'<path fill="currentColor" fill-rule="evenodd" d="{o_path}"/><path fill="currentColor" d="{q_tail}"/>',
    }

    # ── R — Balanced R (114u wide) ────────────────────────────────────────────
    rx = 10.0 + fl
    r_bow_x = rx + 98.0
    r_bot_y = 104.0
    r_mid_y = (y0 + r_bot_y) * 0.5
    r_bowl = (
        f"M {rx + 2:.1f},{y0:.1f} L {rx + 52:.1f},{y0:.1f} "
        f"C {r_bow_x - 10:.1f},{y0:.1f} {r_bow_x:.1f},{y0 + 16:.1f} {r_bow_x:.1f},{r_mid_y:.1f} "
        f"C {r_bow_x:.1f},{r_bot_y - 15:.1f} {r_bow_x - 11:.1f},{r_bot_y:.1f} {rx + 51:.1f},{r_bot_y:.1f} "
        f"L {rx + ws - 4:.1f},{r_bot_y:.1f} L {rx + ws - 4:.1f},{r_bot_y - hb:.1f} L {rx + 48:.1f},{r_bot_y - hb:.1f} "
        f"C {r_bow_x - wb:.1f},{r_bot_y - hb:.1f} {r_bow_x - wb:.1f},{r_bot_y - hb - 7:.1f} {r_bow_x - wb:.1f},{r_mid_y:.1f} "
        f"C {r_bow_x - wb:.1f},{y0 + hb + 7:.1f} {r_bow_x - wb:.1f},{y0 + hb:.1f} {rx + 48:.1f},{y0 + hb:.1f} "
        f"L {rx + 4:.1f},{y0 + hb:.1f} Z"
    )
    r_leg_end = r_bow_x + 11.0
    r_leg = (
        f"M {rx + 49:.1f},{r_bot_y - hb * 0.55:.1f} L {rx + 74:.1f},{r_bot_y - hb * 0.65:.1f} "
        f"C {rx + 86:.1f},{r_bot_y + 18:.1f} {r_leg_end - 12:.1f},{y1 - 18:.1f} {r_leg_end:.1f},{y1:.1f} "
        f"L {r_leg_end - (ws + 8):.1f},{y1:.1f} "
        f"C {r_leg_end - (ws + 16):.1f},{y1 - 18:.1f} {rx + 59:.1f},{r_bot_y + 20:.1f} {rx + 46:.1f},{r_bot_y - 1:.1f} Z"
    )
    g["R"] = {
        "adv": int(r_leg_end + 6),
        "svg": f'<path fill="currentColor" d="{flared_stem(rx, y0, y1, ws, fl, fl, fl, 0)}"/><path fill="currentColor" d="{r_bowl}"/><path fill="currentColor" d="{r_leg}"/>',
    }

    # ── S — Sculpted humanist S with calligraphic spine contrast (106u wide) ──
    s_path = (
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
    g["S"] = {"adv": 122, "svg": f'<path fill="currentColor" d="{s_path}"/>'}

    # ── T — Centered flared column + crisp architectural top bar (114u wide) ──
    t_w = 114.0
    t_cx = 8.0 + t_w * 0.5
    t_bar = (
        f"M 8.0,{y0:.1f} L {8.0 + t_w:.1f},{y0:.1f} "
        f"L {8.0 + t_w - 4.0:.1f},{y0 + hb:.1f} L 12.0,{y0 + hb:.1f} Z"
    )
    g["T"] = {
        "adv": int(t_w + 16),
        "svg": f'<path fill="currentColor" d="{flared_stem(t_cx - ws * 0.5, y0, y1, ws, fl, fl, 0, 0)}"/><path fill="currentColor" d="{t_bar}"/>',
    }

    # ── U — 180° architectural mirror of capital A ────────────────────────────
    u_path = (
        "M 8.5,28.0 L 44.0,28.0 "
        "L 44.0,106.5 "
        "C 44.2,128.5 51.8,143.0 69.0,143.0 "
        "C 86.2,143.0 93.8,128.5 94.0,106.5 "
        "L 94.0,28.0 L 129.5,28.0 "
        "C 127.6,35.5 126.6,45.0 126.2,57.0 "
        "L 125.2,107.5 "
        "C 124.5,144.0 105.0,167.5 69.0,167.5 "
        "C 33.0,167.5 13.5,144.0 12.8,107.5 "
        "L 11.8,57.0 "
        "C 11.4,45.0 10.4,35.5 8.5,28.0 Z"
    )
    g["U"] = {"adv": 136, "svg": f'<path fill="currentColor" d="{u_path}"/>'}

    # ── V — Concave bell-flared V (120u wide) ─────────────────────────────────
    v_path = (
        "M 6.0,28.0 L 42.0,28.0 "
        "C 46.5,52.0 54.0,88.0 66.0,130.0 "
        "C 78.0,88.0 85.5,52.0 90.0,28.0 "
        "L 126.0,28.0 "
        "C 117.0,56.0 104.0,104.0 80.5,164.0 "
        "L 51.5,164.0 "
        "C 28.0,104.0 15.0,56.0 6.0,28.0 Z"
    )
    g["V"] = {"adv": 132, "svg": f'<path fill="currentColor" d="{v_path}"/>'}

    # ── W — Double concave-flared V with proud center peak (148u wide) ───────
    w_path = (
        "M 6.0,28.0 L 38.0,28.0 "
        "C 42.0,58.0 47.0,94.0 54.0,126.0 "
        "L 71.5,44.0 L 92.5,44.0 "
        "L 110.0,126.0 "
        "C 117.0,94.0 122.0,58.0 126.0,28.0 "
        "L 158.0,28.0 "
        "C 148.0,64.0 137.0,114.0 123.5,164.0 "
        "L 95.5,164.0 L 82.0,98.0 L 68.5,164.0 L 40.5,164.0 "
        "C 27.0,114.0 16.0,64.0 6.0,28.0 Z"
    )
    g["W"] = {"adv": 164, "svg": f'<path fill="currentColor" d="{w_path}"/>'}

    # ── X — Balanced crossing concave-flared strokes (118u wide) ──────────────
    x_s1 = (
        "M 8.0,28.0 L 42.5,28.0 "
        "C 56.0,58.0 84.0,118.0 123.0,164.0 "
        "L 88.5,164.0 "
        "C 74.0,132.0 46.0,72.0 8.0,28.0 Z"
    )
    x_s2 = (
        "M 90.0,28.0 L 122.0,28.0 "
        "C 85.0,72.0 58.0,132.0 41.0,164.0 "
        "L 8.5,164.0 "
        "C 46.5,118.0 73.5,58.0 90.0,28.0 Z"
    )
    g["X"] = {"adv": 130, "svg": f'<path fill="currentColor" d="{x_s1}"/><path fill="currentColor" d="{x_s2}"/>'}

    # ── Y — Concave-flared upper arms into grounded flared column (116u wide) ─
    y_cx = 64.0
    y_arms = (
        "M 6.0,28.0 L 41.0,28.0 "
        "C 47.0,49.0 55.0,71.0 64.0,91.0 "
        "C 73.0,71.0 81.0,49.0 87.0,28.0 "
        "L 122.0,28.0 "
        "C 109.0,58.0 95.0,86.0 78.2,109.0 "
        "L 49.8,109.0 "
        "C 33.0,86.0 19.0,58.0 6.0,28.0 Z"
    )
    g["Y"] = {
        "adv": 128,
        "svg": f'<path fill="currentColor" d="{y_arms}"/><path fill="currentColor" d="{flared_stem(y_cx - ws * 0.5, 94.0, y1, ws, fl, fl, 0, 0)}"/>',
    }

    # ── Z — Crisp E-style bars + rich sweeping diagonal (108u wide) ───────────
    z_path = (
        f"M 11.0,{y0:.1f} L 116.0,{y0:.1f} L 116.0,{y0 + 18.0:.1f} "
        f"L 44.0,{y1 - hb:.1f} L 118.0,{y1 - hb:.1f} L 114.5,{y1:.1f} "
        f"L 8.0,{y1:.1f} L 8.0,{y1 - 18.0:.1f} "
        f"L 80.0,{y0 + hb:.1f} L 14.5,{y0 + hb:.1f} Z"
    )
    g["Z"] = {"adv": 126, "svg": f'<path fill="currentColor" d="{z_path}"/>'}

    return g


def build_lowercase_alphabet():
    y1, ya, yd = 164.0, 26.0, 198.0
    xh = 136.0 * 0.685
    yx = y1 - xh
    ym = (yx + y1) * 0.5
    ws = 26.0
    wb = 17.2
    w_bowl = 26.5
    fl = 4.6
    ov = 2.5
    e_arch = 5.0
    e_bar_w = 15.8
    g = {}

    # ── a — Clean Single-Story Humanist 'a' (matches b, d, g, p, q bowls) ─────
    ax_l = 8.0
    a_stem_x = ax_l + 67.0
    g["a"] = {
        "adv": int(a_stem_x + ws + 9 + fl),
        "svg": (
            f'<path fill="currentColor" d="{flared_stem(a_stem_x, yx, y1, ws, 0, fl, 0, fl * 0.85)}"/>'
            f'<path fill="currentColor" fill-rule="evenodd" d="{bowl_oval(a_stem_x, ax_l, yx, y1, wb, w_bowl, ov, "left")}"/>'
        ),
    }

    # ── b — Twin of p with ascender stem ──────────────────────────────────────
    bx = 9.0 + fl
    b_right = bx + ws + 68.0
    g["b"] = {
        "adv": int(b_right + 8),
        "svg": f'<path fill="currentColor" d="{flared_stem(bx, ya, y1, ws, fl, 0, fl, fl * 0.75)}"/><path fill="currentColor" fill-rule="evenodd" d="{bowl_oval(bx + ws, b_right, yx, y1, wb, w_bowl, ov, "right")}"/>',
    }

    # ── c — Sibling of e oval ─────────────────────────────────────────────────
    cx0, cw = 8.0, 90.0
    ccx = cx0 + cw * 0.54
    c_path = (
        f"M {cx0 + cw:.1f},{yx + 16:.1f} "
        f"C {cx0 + cw - 9:.1f},{yx + 2:.1f} {ccx + 16:.1f},{yx - ov:.1f} {ccx:.1f},{yx - ov:.1f} "
        f"C {cx0 + 16:.1f},{yx - ov:.1f} {cx0:.1f},{yx + 18:.1f} {cx0:.1f},{ym:.1f} "
        f"C {cx0:.1f},{y1 - 18:.1f} {cx0 + 16:.1f},{y1 + ov:.1f} {ccx:.1f},{y1 + ov:.1f} "
        f"C {ccx + 17:.1f},{y1 + ov:.1f} {cx0 + cw - 8:.1f},{y1 - 3:.1f} {cx0 + cw:.1f},{y1 - 16:.1f} "
        f"L {cx0 + cw - 13:.1f},{y1 - 27:.1f} "
        f"C {cx0 + cw - 19:.1f},{y1 - 18:.1f} {ccx + 11:.1f},{y1 - wb + 1:.1f} {ccx + 1:.1f},{y1 - wb + 1:.1f} "
        f"C {cx0 + w_bowl + 6:.1f},{y1 - wb + 1:.1f} {cx0 + w_bowl:.1f},{y1 - 24:.1f} {cx0 + w_bowl:.1f},{ym:.1f} "
        f"C {cx0 + w_bowl:.1f},{yx + 24:.1f} {cx0 + w_bowl + 6:.1f},{yx + wb - 1:.1f} {ccx + 1:.1f},{yx + wb - 1:.1f} "
        f"C {ccx + 11:.1f},{yx + wb - 1:.1f} {cx0 + cw - 19:.1f},{yx + 18:.1f} {cx0 + cw - 13:.1f},{yx + 27:.1f} Z"
    )
    g["c"] = {"adv": int(cx0 + cw + 7), "svg": f'<path fill="currentColor" d="{c_path}"/>'}

    # ── d — Balanced d ────────────────────────────────────────────────────────
    dx_l = 8.0
    d_stem_x = dx_l + 68.0
    g["d"] = {
        "adv": int(d_stem_x + ws + 9 + fl),
        "svg": f'<path fill="currentColor" d="{flared_stem(d_stem_x, ya, y1, ws, 0, fl, fl * 0.75, fl)}"/><path fill="currentColor" fill-rule="evenodd" d="{bowl_oval(d_stem_x, dx_l, yx, y1, wb, w_bowl, ov, "left")}"/>',
    }

    # ── e — Balanced e with vaulted crossbar ──────────────────────────────────
    ex, ew = 8.0, 94.0
    ecx = ex + ew * 0.5
    e_bar_mid = ym - 2.0
    e_bar_top = e_bar_mid - e_bar_w * 0.48
    e_bar_bot = e_bar_mid + e_bar_w * 0.52
    e_left_in = ex + w_bowl
    e_right_in = ex + ew - w_bowl * 0.88
    e_path = (
        f"M {ex + ew:.1f},{e_bar_bot - 1.0:.1f} "
        f"C {ex + ew + 0.5:.1f},{yx + 16:.1f} {ecx + 28:.1f},{yx - ov:.1f} {ecx + 1:.1f},{yx - ov:.1f} "
        f"C {ecx - 29:.1f},{yx - ov:.1f} {ex:.1f},{yx + 18:.1f} {ex:.1f},{ym:.1f} "
        f"C {ex:.1f},{y1 - 17:.1f} {ecx - 27:.1f},{y1 + ov:.1f} {ecx + 5:.1f},{y1 + ov:.1f} "
        f"C {ecx + 24:.1f},{y1 + ov:.1f} {ex + ew - 9:.1f},{y1 - 4:.1f} {ex + ew - 3.5:.1f},{y1 - 12:.1f} "
        f"L {ex + ew - 12.5:.1f},{y1 - 23.0:.1f} "
        f"C {ex + ew - 19:.1f},{y1 - 17:.1f} {ecx + 16:.1f},{y1 - wb + 1.0:.1f} {ecx + 5:.1f},{y1 - wb + 1.0:.1f} "
        f"C {ecx - 12:.1f},{y1 - wb + 1.0:.1f} {e_left_in:.1f},{y1 - 24:.1f} {e_left_in:.1f},{e_bar_bot:.1f} "
        f"Q {ecx:.1f},{e_bar_bot - e_arch:.1f} {ex + ew:.1f},{e_bar_bot - 1.0:.1f} Z "
        f"M {ecx + 0.5:.1f},{yx + wb - 1.0:.1f} "
        f"C {ecx - 12:.1f},{yx + wb - 1.0:.1f} {e_left_in:.1f},{yx + wb + 9:.1f} {e_left_in:.1f},{e_bar_top:.1f} "
        f"Q {ecx:.1f},{e_bar_top - e_arch:.1f} {e_right_in:.1f},{e_bar_top:.1f} "
        f"C {e_right_in:.1f},{yx + wb + 9:.1f} {ecx + 13:.1f},{yx + wb - 1.0:.1f} {ecx + 0.5:.1f},{yx + wb - 1.0:.1f} Z"
    )
    g["e"] = {"adv": int(ex + ew + 8), "svg": f'<path fill="currentColor" fill-rule="evenodd" d="{e_path}"/>'}

    # ── f — Graceful arched ascender + flared base + crisp crossbar ───────────
    fx = 22.0
    f_hook = (
        f"M {fx:.1f},{yx + 16:.1f} L {fx:.1f},{ya + 32:.1f} "
        f"C {fx:.1f},{ya + 10:.1f} {fx + 12:.1f},{ya - 2:.1f} {fx + 35:.1f},{ya - 2:.1f} "
        f"C {fx + 44:.1f},{ya - 2:.1f} {fx + 50:.1f},{ya:.1f} {fx + 55:.1f},{ya + 2:.1f} "
        f"L {fx + 50:.1f},{ya + 20:.1f} "
        f"C {fx + 45:.1f},{ya + 17.5:.1f} {fx + 41:.1f},{ya + 17:.1f} {fx + 37:.1f},{ya + 17:.1f} "
        f"C {fx + 29:.1f},{ya + 17:.1f} {fx + ws:.1f},{ya + 22:.1f} {fx + ws:.1f},{ya + 34:.1f} "
        f"L {fx + ws:.1f},{yx + 16:.1f} Z"
    )
    f_bar = f"M {fx - 14:.1f},{yx:.1f} L {fx + ws + 20:.1f},{yx:.1f} L {fx + ws + 17:.1f},{yx + 16.5:.1f} L {fx - 14:.1f},{yx + 16.5:.1f} Z"
    g["f"] = {
        "adv": int(fx + ws + 24),
        "svg": f'<path fill="currentColor" d="{flared_stem(fx, yx, y1, ws, fl, fl, 0, 0)}"/><path fill="currentColor" d="{f_hook}"/><path fill="currentColor" d="{f_bar}"/>',
    }

    # ── g — Clean humanist single-story g with refined descender hook ────────
    gx_l = 8.0
    g_stem_x = gx_l + 68.0
    g_right = g_stem_x + ws
    g_tail = (
        f"M {g_stem_x:.1f},{yx:.1f} L {g_right + fl * 0.7:.1f},{yx:.1f} "
        f"C {g_right + fl * 0.2:.1f},{yx + 14:.1f} {g_right:.1f},{yx + 28:.1f} {g_right:.1f},{yx + 44:.1f} "
        f"L {g_right:.1f},{yd - 30:.1f} "
        f"C {g_right:.1f},{yd - 7:.1f} {g_right - 16:.1f},{yd + 3:.1f} {g_right - 44:.1f},{yd + 3:.1f} "
        f"C {g_right - 64:.1f},{yd + 3:.1f} {gx_l + 12:.1f},{yd - 3:.1f} {gx_l + 6:.1f},{yd - 12:.1f} "
        f"L {gx_l + 15:.1f},{yd - 25:.1f} "
        f"C {gx_l + 23:.1f},{yd - 18:.1f} {g_right - 56:.1f},{yd - 14:.1f} {g_right - 44:.1f},{yd - 14:.1f} "
        f"C {g_stem_x - 2:.1f},{yd - 14:.1f} {g_stem_x:.1f},{yd - 20:.1f} {g_stem_x:.1f},{yd - 30:.1f} Z"
    )
    g["g"] = {
        "adv": int(g_right + 10 + fl),
        "svg": f'<path fill="currentColor" d="{g_tail}"/><path fill="currentColor" fill-rule="evenodd" d="{bowl_oval(g_stem_x, gx_l, yx, y1, wb, w_bowl, ov, "left")}"/>',
    }

    # ── h — Ascender flared stem + humanist arch ──────────────────────────────
    hx1 = 9.0 + fl
    hx2 = hx1 + ws + 38.0
    g["h"] = {
        "adv": int(hx2 + ws + 9 + fl),
        "svg": f'<path fill="currentColor" d="{flared_stem(hx1, ya, y1, ws, fl, fl, fl, fl * 0.65)}"/><path fill="currentColor" d="{arch_shoulder(hx1 + ws, hx2, yx, y1, ws, wb, fl, ov)}"/>',
    }

    # ── i — Crisp flared stem + cap-aligned optical oval tittle ───────────────
    ix = 9.0 + fl
    icx = ix + ws * 0.5
    g["i"] = {
        "adv": int(ws + 18 + fl * 2),
        "svg": f'<path fill="currentColor" d="{flared_stem(ix, yx, y1, ws, fl, fl, fl * 0.85, fl * 0.85)}"/><ellipse cx="{icx:.1f}" cy="{yx - 27.5:.1f}" rx="{ws * 0.54:.1f}" ry="{ws * 0.50:.1f}" fill="currentColor"/>',
    }

    # ── j — Flared descender hook + matching oval tittle ──────────────────────
    jx_r = 46.0
    jx_l = jx_r - ws
    jcx = jx_l + ws * 0.5
    j_path = (
        f"M {jx_l - fl * 0.85:.1f},{yx:.1f} L {jx_r + fl * 0.85:.1f},{yx:.1f} "
        f"C {jx_r + fl * 0.25:.1f},{yx + 16:.1f} {jx_r:.1f},{yx + 34:.1f} {jx_r:.1f},{yx + 50:.1f} "
        f"L {jx_r:.1f},{yd - 30:.1f} "
        f"C {jx_r:.1f},{yd - 6:.1f} {jx_r - 12:.1f},{yd + 4:.1f} {jx_r - 34:.1f},{yd + 4:.1f} "
        f"C {jx_r - 41:.1f},{yd + 4:.1f} {jx_r - 46:.1f},{yd + 2:.1f} {jx_r - 50:.1f},{yd:.1f} "
        f"L {jx_r - 46:.1f},{yd - 18:.1f} "
        f"C {jx_r - 42:.1f},{yd - 15:.1f} {jx_r - 38:.1f},{yd - 14:.1f} {jx_r - 34:.1f},{yd - 14:.1f} "
        f"C {jx_l - 1:.1f},{yd - 14:.1f} {jx_l:.1f},{yd - 20:.1f} {jx_l:.1f},{yd - 30:.1f} "
        f"L {jx_l:.1f},{yx + 50:.1f} "
        f"C {jx_l:.1f},{yx + 34:.1f} {jx_l - fl * 0.25:.1f},{yx + 16:.1f} {jx_l - fl * 0.85:.1f},{yx:.1f} Z"
    )
    g["j"] = {
        "adv": int(jx_r + 12 + fl),
        "svg": f'<path fill="currentColor" d="{j_path}"/><ellipse cx="{jcx:.1f}" cy="{yx - 27.5:.1f}" rx="{ws * 0.54:.1f}" ry="{ws * 0.50:.1f}" fill="currentColor"/>',
    }

    # ── k — Ascender stem with unified diagonal junction ──────────────────────
    kx = 9.0 + fl
    k_top_r = kx + 84.0
    k_bot_r = kx + 91.0
    k_join_y = yx + xh * 0.54
    k_up = (
        f"M {kx + ws - 9:.1f},{k_join_y - 10:.1f} "
        f"C {kx + ws + 14:.1f},{k_join_y - 25:.1f} {k_top_r - 36:.1f},{yx + 14:.1f} {k_top_r - 24:.1f},{yx:.1f} "
        f"L {k_top_r + 6:.1f},{yx:.1f} "
        f"C {k_top_r - 11:.1f},{yx + 19:.1f} {kx + ws + 18:.1f},{k_join_y - 6:.1f} {kx + ws - 6:.1f},{k_join_y + 13:.1f} Z"
    )
    k_lo = (
        f"M {kx + ws - 6:.1f},{k_join_y - 4:.1f} "
        f"L {kx + ws + 14:.1f},{k_join_y - 14:.1f} "
        f"C {kx + ws + 33:.1f},{k_join_y + 6:.1f} {k_bot_r - 13:.1f},{y1 - 15:.1f} {k_bot_r:.1f},{y1:.1f} "
        f"L {k_bot_r - (ws + 8):.1f},{y1:.1f} "
        f"C {k_bot_r - (ws + 18):.1f},{y1 - 15:.1f} {kx + ws + 14:.1f},{k_join_y + 9:.1f} {kx + ws - 6:.1f},{k_join_y + 5:.1f} Z"
    )
    g["k"] = {
        "adv": int(k_bot_r + 5),
        "svg": f'<path fill="currentColor" d="{flared_stem(kx, ya, y1, ws, fl, fl, fl, fl * 0.55)}"/><path fill="currentColor" d="{k_up}"/><path fill="currentColor" d="{k_lo}"/>',
    }

    # ── l — Crisp flared ascender with subtle rightward curved tail (sibling of t, distinct from I) ─
    lx = 9.0 + fl
    l_path = (
        f"M {lx - fl:.1f},{ya:.1f} L {lx + ws + fl * 0.65:.1f},{ya:.1f} "
        f"C {lx + ws + fl * 0.15:.1f},{ya + 22:.1f} {lx + ws:.1f},{ya + 48:.1f} {lx + ws:.1f},{ya + 70:.1f} "
        f"L {lx + ws:.1f},{y1 - 26:.1f} "
        f"C {lx + ws:.1f},{y1 - 17.5:.1f} {lx + ws + 3.6:.1f},{y1 - 14.8:.1f} {lx + ws + 10.9:.1f},{y1 - 14.8:.1f} "
        f"C {lx + ws + 14.4:.1f},{y1 - 14.8:.1f} {lx + ws + 17.2:.1f},{y1 - 15.4:.1f} {lx + ws + 19.9:.1f},{y1 - 16.4:.1f} "
        f"L {lx + ws + 21.9:.1f},{y1 - 2.0:.1f} "
        f"C {lx + ws + 16.4:.1f},{y1 + 1.0:.1f} {lx + ws + 9.9:.1f},{y1 + ov:.1f} {lx + ws + 2.4:.1f},{y1 + ov:.1f} "
        f"C {lx + 7.9:.1f},{y1 + ov:.1f} {lx:.1f},{y1 - 9.5:.1f} {lx:.1f},{y1 - 27:.1f} "
        f"L {lx:.1f},{ya + 70:.1f} "
        f"C {lx:.1f},{ya + 48:.1f} {lx - fl * 0.25:.1f},{ya + 22:.1f} {lx - fl:.1f},{ya:.1f} Z"
    )
    g["l"] = {"adv": 64, "svg": f'<path fill="currentColor" d="{l_path}"/>'}

    # ── m — Flared stem + two balanced humanist arches ────────────────────────
    mx1 = 9.0 + fl
    m_ws = ws * 0.94
    mx2 = mx1 + m_ws + 31.0
    mx3 = mx2 + m_ws + 31.0
    g["m"] = {
        "adv": int(mx3 + m_ws + 9 + fl),
        "svg": (
            f'<path fill="currentColor" d="{flared_stem(mx1, yx, y1, m_ws, fl, fl, fl * 0.85, 0)}"/>'
            f'<path fill="currentColor" d="{arch_shoulder(mx1 + m_ws, mx2, yx, y1, m_ws, wb * 0.96, fl * 0.9, ov)}"/>'
            f'<path fill="currentColor" d="{arch_shoulder(mx2 + m_ws, mx3, yx, y1, m_ws, wb * 0.96, fl, ov)}"/>'
        ),
    }

    # ── n — Flared stem + single humanist arch ────────────────────────────────
    nx1 = 9.0 + fl
    nx2 = nx1 + ws + 38.0
    g["n"] = {
        "adv": int(nx2 + ws + 9 + fl),
        "svg": f'<path fill="currentColor" d="{flared_stem(nx1, yx, y1, ws, fl, fl, fl * 0.85, 0)}"/><path fill="currentColor" d="{arch_shoulder(nx1 + ws, nx2, yx, y1, ws, wb, fl, ov)}"/>',
    }

    # ── o — Modulated humanist oval (96u wide, sibling of e/p/d) ──────────────
    ox, ow = 8.0, 96.0
    ocx = ox + ow * 0.5
    o_in_l = ox + w_bowl
    o_in_r = ox + ow - w_bowl
    o_path = (
        f"M {ocx:.1f},{yx - ov:.1f} "
        f"C {ox + ow - 13:.1f},{yx - ov:.1f} {ox + ow:.1f},{yx + 18:.1f} {ox + ow:.1f},{ym:.1f} "
        f"C {ox + ow:.1f},{y1 - 18:.1f} {ox + ow - 13:.1f},{y1 + ov:.1f} {ocx:.1f},{y1 + ov:.1f} "
        f"C {ox + 13:.1f},{y1 + ov:.1f} {ox:.1f},{y1 - 18:.1f} {ox:.1f},{ym:.1f} "
        f"C {ox:.1f},{yx + 18:.1f} {ox + 13:.1f},{yx - ov:.1f} {ocx:.1f},{yx - ov:.1f} Z "
        f"M {ocx:.1f},{yx + wb - 1:.1f} "
        f"C {o_in_l + 6:.1f},{yx + wb - 1:.1f} {o_in_l:.1f},{yx + 24:.1f} {o_in_l:.1f},{ym:.1f} "
        f"C {o_in_l:.1f},{y1 - 24:.1f} {o_in_l + 6:.1f},{y1 - wb + 1:.1f} {ocx:.1f},{y1 - wb + 1:.1f} "
        f"C {o_in_r - 6:.1f},{y1 - wb + 1:.1f} {o_in_r:.1f},{y1 - 24:.1f} {o_in_r:.1f},{ym:.1f} "
        f"C {o_in_r:.1f},{yx + 24:.1f} {o_in_r - 6:.1f},{yx + wb - 1:.1f} {ocx:.1f},{yx + wb - 1:.1f} Z"
    )
    g["o"] = {"adv": int(ox + ow + 8), "svg": f'<path fill="currentColor" fill-rule="evenodd" d="{o_path}"/>'}

    # ── p — Balanced p ────────────────────────────────────────────────────────
    px = 9.0 + fl
    p_right = px + ws + 68.0
    g["p"] = {
        "adv": int(p_right + 8),
        "svg": f'<path fill="currentColor" d="{flared_stem(px, yx, yd, ws, fl, fl, fl * 0.85, 0)}"/><path fill="currentColor" fill-rule="evenodd" d="{bowl_oval(px + ws, p_right, yx, y1, wb, w_bowl, ov, "right")}"/>',
    }

    # ── q — Exact mirror of p with descender stem ─────────────────────────────
    qx_l = 8.0
    q_stem_x = qx_l + 68.0
    g["q"] = {
        "adv": int(q_stem_x + ws + 9 + fl),
        "svg": f'<path fill="currentColor" d="{flared_stem(q_stem_x, yx, yd, ws, fl, fl, 0, fl * 0.85)}"/><path fill="currentColor" fill-rule="evenodd" d="{bowl_oval(q_stem_x, qx_l, yx, y1, wb, w_bowl, ov, "left")}"/>',
    }

    # ── r — Balanced r ────────────────────────────────────────────────────────
    rx = 9.0 + fl
    r_end_x = rx + ws + 38.0
    r_arch = (
        f"M {rx + ws - 6:.1f},{yx + 25:.1f} "
        f"C {rx + ws + 2:.1f},{yx + 4:.1f} {rx + ws + 14:.1f},{yx - ov:.1f} {rx + ws + 27:.1f},{yx - ov:.1f} "
        f"C {rx + ws + 33:.1f},{yx - ov:.1f} {rx + ws + 36.5:.1f},{yx - 0.5:.1f} {r_end_x:.1f},{yx + 1.5:.1f} "
        f"L {r_end_x - 5.0:.1f},{yx + wb + 3.0:.1f} "
        f"C {rx + ws + 29:.1f},{yx + wb + 0.5:.1f} {rx + ws + 23:.1f},{yx + wb:.1f} {rx + ws + 17:.1f},{yx + wb + 1.0:.1f} "
        f"C {rx + ws + 7:.1f},{yx + wb + 3.5:.1f} {rx + ws:.1f},{yx + 34:.1f} {rx + ws - 2:.1f},{yx + 48:.1f} Z"
    )
    g["r"] = {
        "adv": int(r_end_x + 4),
        "svg": f'<path fill="currentColor" d="{flared_stem(rx, yx, y1, ws, fl, fl, fl * 0.85, 0)}"/><path fill="currentColor" d="{r_arch}"/>',
    }

    # ── s — Sculpted lowercase humanist s ─────────────────────────────────────
    s_lo = (
        f"M 84.0,{yx + 13.0:.1f} "
        f"C 76.0,{yx + 2.0:.1f} 63.5,{yx - ov:.1f} 48.0,{yx - ov:.1f} "
        f"C 24.5,{yx - ov:.1f} 10.5,{yx + 10.5:.1f} 10.5,{yx + 26.5:.1f} "
        f"C 10.5,{yx + 41.5:.1f} 22.5,{yx + 49.5:.1f} 45.0,{yx + 54.5:.1f} "
        f"C 61.5,{yx + 58.0:.1f} 67.5,{yx + 61.5:.1f} 67.5,{yx + 69.5:.1f} "
        f"C 67.5,{y1 - 16.5:.1f} 58.5,{y1 - 14.2:.1f} 45.5,{y1 - 14.2:.1f} "
        f"C 33.5,{y1 - 14.2:.1f} 24.5,{y1 - 18.0:.1f} 18.0,{y1 - 25.5:.1f} "
        f"L 7.0,{y1 - 11.5:.1f} "
        f"C 15.5,{y1 - 1.5:.1f} 28.5,{y1 + ov:.1f} 46.5,{y1 + ov:.1f} "
        f"C 73.5,{y1 + ov:.1f} 89.5,{y1 - 11.0:.1f} 89.5,{y1 - 29.0:.1f} "
        f"C 89.5,{yx + 52.0:.1f} 77.0,{yx + 43.5:.1f} 53.5,{yx + 38.5:.1f} "
        f"C 37.5,{yx + 35.0:.1f} 32.5,{yx + 31.5:.1f} 32.5,{yx + 24.5:.1f} "
        f"C 32.5,{yx + 16.5:.1f} 39.5,{yx + 12.5:.1f} 49.5,{yx + 12.5:.1f} "
        f"C 59.5,{yx + 12.5:.1f} 67.0,{yx + 16.5:.1f} 72.5,{yx + 24.0:.1f} Z"
    )
    g["s"] = {"adv": 97, "svg": f'<path fill="currentColor" d="{s_lo}"/>'}

    # ── t — Crisp flared stem with gentle curved foot & crossbar ──────────────
    tx = 20.0
    t_body = (
        f"M {tx - fl * 0.5:.1f},44.0 L {tx + ws + fl * 0.4:.1f},44.0 "
        f"L {tx + ws:.1f},{y1 - 24:.1f} "
        f"C {tx + ws:.1f},{y1 - 16:.1f} {tx + ws + 4:.1f},{y1 - 14:.1f} {tx + ws + 12:.1f},{y1 - 14:.1f} "
        f"C {tx + ws + 16:.1f},{y1 - 14:.1f} {tx + ws + 19:.1f},{y1 - 14.5:.1f} {tx + ws + 22:.1f},{y1 - 15.5:.1f} "
        f"L {tx + ws + 24:.1f},{y1 - 1.5:.1f} "
        f"C {tx + ws + 18:.1f},{y1 + 1.5:.1f} {tx + ws + 11:.1f},{y1 + ov:.1f} {tx + ws + 3:.1f},{y1 + ov:.1f} "
        f"C {tx + 8:.1f},{y1 + ov:.1f} {tx:.1f},{y1 - 9:.1f} {tx:.1f},{y1 - 26:.1f} Z"
    )
    t_bar = f"M {tx - 13:.1f},{yx:.1f} L {tx + ws + 21:.1f},{yx:.1f} L {tx + ws + 18:.1f},{yx + 16.5:.1f} L {tx - 13:.1f},{yx + 16.5:.1f} Z"
    g["t"] = {"adv": int(tx + ws + 28), "svg": f'<path fill="currentColor" d="{t_body}"/><path fill="currentColor" d="{t_bar}"/>'}

    # ── u — Inverted humanist arch + flared right stem ────────────────────────
    ux1 = 9.0 + fl
    ux2 = ux1 + ws + 38.0
    u_arch = (
        f"M {ux1 - fl * 0.85:.1f},{yx:.1f} L {ux1 + ws + fl * 0.4:.1f},{yx:.1f} "
        f"C {ux1 + ws:.1f},{yx + 12:.1f} {ux1 + ws:.1f},{yx + 22:.1f} {ux1 + ws:.1f},{yx + 34:.1f} "
        f"L {ux1 + ws:.1f},{y1 - 33:.1f} "
        f"C {ux1 + ws:.1f},{y1 - wb - 3:.1f} {(ux1 + ws + ux2) * 0.5 - 10:.1f},{y1 - wb + 1:.1f} {(ux1 + ws + ux2) * 0.5:.1f},{y1 - wb + 1:.1f} "
        f"C {ux2 - 6:.1f},{y1 - wb + 1:.1f} {ux2:.1f},{y1 - wb - 11:.1f} {ux2 + 2:.1f},{y1 - 38:.1f} "
        f"L {ux2 + 7:.1f},{y1 - 21:.1f} "
        f"C {ux2 - 3:.1f},{y1 - 3:.1f} {(ux1 + ux2) * 0.5 + 14:.1f},{y1 + ov:.1f} {(ux1 + ux2) * 0.5 + 2:.1f},{y1 + ov:.1f} "
        f"C {ux1 + 12:.1f},{y1 + ov:.1f} {ux1:.1f},{y1 - 13:.1f} {ux1:.1f},{y1 - 34:.1f} "
        f"L {ux1:.1f},{yx + 24:.1f} "
        f"C {ux1:.1f},{yx + 12:.1f} {ux1 - fl * 0.3:.1f},{yx + 4:.1f} {ux1 - fl * 0.85:.1f},{yx:.1f} Z"
    )
    g["u"] = {
        "adv": int(ux2 + ws + 9 + fl),
        "svg": f'<path fill="currentColor" d="{u_arch}"/><path fill="currentColor" d="{flared_stem(ux2, yx, y1, ws, 0, fl, fl * 0.4, fl * 0.85)}"/>',
    }

    # ── v — Lowercase concave-flared v ────────────────────────────────────────
    v_lo = (
        f"M 6.0,{yx:.1f} L 35.5,{yx:.1f} "
        f"C 40.0,{yx + 22:.1f} 46.5,{yx + 48:.1f} 54.0,{y1 - 24:.1f} "
        f"C 61.5,{yx + 48:.1f} 68.0,{yx + 22:.1f} 72.5,{yx:.1f} "
        f"L 102.0,{yx:.1f} "
        f"C 93.0,{yx + 26:.1f} 81.5,{yx + 58:.1f} 66.5,{y1:.1f} "
        f"L 41.5,{y1:.1f} "
        f"C 26.5,{yx + 58:.1f} 15.0,{yx + 26:.1f} 6.0,{yx:.1f} Z"
    )
    g["v"] = {"adv": 108, "svg": f'<path fill="currentColor" d="{v_lo}"/>'}

    # ── w — Lowercase concave-flared w with proud center peak ────────────────
    w_lo = (
        f"M 6.0,{yx:.1f} L 33.5,{yx:.1f} "
        f"C 37.5,{yx + 24:.1f} 42.0,{yx + 50:.1f} 48.0,{y1 - 26:.1f} "
        f"L 62.0,{yx + 10:.1f} L 80.0,{yx + 10:.1f} "
        f"L 94.0,{y1 - 26:.1f} "
        f"C 100.0,{yx + 50:.1f} 104.5,{yx + 24:.1f} 108.5,{yx:.1f} "
        f"L 136.0,{yx:.1f} "
        f"C 127.0,{yx + 28:.1f} 117.5,{yx + 62:.1f} 106.0,{y1:.1f} "
        f"L 82.0,{y1:.1f} L 71.0,{yx + 44:.1f} L 60.0,{y1:.1f} L 36.0,{y1:.1f} "
        f"C 24.5,{yx + 62:.1f} 15.0,{yx + 28:.1f} 6.0,{yx:.1f} Z"
    )
    g["w"] = {"adv": 142, "svg": f'<path fill="currentColor" d="{w_lo}"/>'}

    # ── x — Balanced lowercase crossing strokes ───────────────────────────────
    x1_lo = f"M 8.0,{yx:.1f} L 37.5,{yx:.1f} C 49.0,{yx + 24:.1f} 71.0,{y1 - 26:.1f} 98.0,{y1:.1f} L 68.5,{y1:.1f} C 56.5,{y1 - 24:.1f} 34.5,{yx + 26:.1f} 8.0,{yx:.1f} Z"
    x2_lo = f"M 70.0,{yx:.1f} L 97.0,{yx:.1f} C 70.5,{yx + 26:.1f} 48.5,{y1 - 24:.1f} 36.0,{y1:.1f} L 8.5,{y1:.1f} C 35.5,{y1 - 26:.1f} 57.5,{yx + 24:.1f} 70.0,{yx:.1f} Z"
    g["x"] = {"adv": 105, "svg": f'<path fill="currentColor" d="{x1_lo}"/><path fill="currentColor" d="{x2_lo}"/>'}

    # ── y — Unified concave-flared descender ──────────────────────────────────
    y_lo = (
        f"M 6.0,{yx:.1f} L 35.5,{yx:.1f} "
        f"C 40.5,{yx + 24:.1f} 46.5,{yx + 48:.1f} 54.5,{y1 - 26:.1f} "
        f"C 62.0,{yx + 48:.1f} 68.0,{yx + 24:.1f} 73.0,{yx:.1f} "
        f"L 102.5,{yx:.1f} "
        f"C 91.0,{yx + 34:.1f} 78.5,{y1 - 12:.1f} 64.5,{y1 + 14:.1f} "
        f"C 55.5,{yd - 4:.1f} 46.0,{yd + 3:.1f} 31.5,{yd + 3:.1f} "
        f"C 24.5,{yd + 3:.1f} 19.0,{yd + 1:.1f} 14.5,{yd - 2:.1f} "
        f"L 19.5,{yd - 19:.1f} "
        f"C 23.5,{yd - 16.5:.1f} 27.5,{yd - 15.5:.1f} 31.5,{yd - 15.5:.1f} "
        f"C 39.2,{yd - 15.5:.1f} 43.2,{yd - 19.5:.1f} 46.0,{y1 - 1.5:.1f} "
        f"C 31.5,{yx + 62:.1f} 16.5,{yx + 28:.1f} 6.0,{yx:.1f} Z"
    )
    g["y"] = {"adv": 108, "svg": f'<path fill="currentColor" d="{y_lo}"/>'}

    # ── z — Crisp lowercase z matching Z ──────────────────────────────────────
    z_lo = (
        f"M 10.0,{yx:.1f} L 92.0,{yx:.1f} L 92.0,{yx + 15.0:.1f} "
        f"L 37.5,{y1 - wb:.1f} L 94.0,{y1 - wb:.1f} L 91.0,{y1:.1f} "
        f"L 8.0,{y1:.1f} L 8.0,{y1 - 15.0:.1f} "
        f"L 62.5,{yx + wb:.1f} L 13.0,{yx + wb:.1f} Z"
    )
    g["z"] = {"adv": 102, "svg": f'<path fill="currentColor" d="{z_lo}"/>'}

    return g

