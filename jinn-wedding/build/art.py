"""Shared cut-paper art for the Jinn Wedding scenes. Every function returns SVG markup.
Ids are prefixed by the scene id so they stay unique across the assembled page."""

# palette
NOW = dict(wall="#A88B67", shade="#7C6347", floor="#6E5840", light="#F4E4C1", ink="#3B2E22", sky="#EBDDBD")
THEN = dict(ground="#101B30", wall="#1C2740", deep="#0A1222", gold="#E3AE4E", lamp="#F6D58E", cream="#F3E6CC")
RED = "#A3302A"

WOMAN = ("M50 18 C30 18 25 38 28 58 C30 70 22 80 19 92 L81 92 C78 80 70 70 72 58 C75 38 70 18 50 18 Z "
         "M27 88 C20 130 18 172 13 220 C8 262 4 284 0 300 L100 300 C96 284 92 262 87 220 C82 172 80 130 73 88 Z")
BRIDE_VEIL = "M50 10 C20 10 14 50 20 90 C10 160 -6 240 -30 300 L130 300 C106 240 90 160 80 90 C86 50 80 10 50 10 Z"
PROFILE = ("M120 40 C220 0 330 40 350 140 L352 170 C360 185 372 200 378 214 C381 222 374 226 366 228 "
           "L362 244 C366 250 364 256 358 258 C362 266 360 274 352 278 C346 300 336 316 312 320 "
           "C300 322 290 330 286 345 L280 400 C320 420 360 450 380 500 L0 500 C10 420 30 360 50 300 "
           "C40 220 50 120 120 40 Z")


def paper_defs(p):
    return f'''<defs>
  <filter id="{p}-sh" x="-20%" y="-20%" width="140%" height="140%">
    <feDropShadow dx="6" dy="8" stdDeviation="0" flood-color="#000" flood-opacity="0.35"/>
  </filter>
  <filter id="{p}-shs" x="-20%" y="-20%" width="140%" height="140%">
    <feDropShadow dx="3" dy="4" stdDeviation="0" flood-color="#000" flood-opacity="0.3"/>
  </filter>
</defs>'''


def woman(x, y, h, fill, gid, trim=None, drum=False, extra_cls=""):
    """A woman in an abaya and headscarf, feet at (x, y), height h. Outer g positions, inner g (gid) animates."""
    s = h / 300
    t = ""
    if trim:
        t = f'<path d="M6 284 C40 290 60 290 94 284" fill="none" stroke="{trim}" stroke-width="5"/>'
    d = ""
    if drum:
        d = (f'<circle cx="50" cy="128" r="36" fill="#E9D7AE" stroke="#8A6A3A" stroke-width="7"/>'
             f'<circle cx="50" cy="128" r="27" fill="none" stroke="#C9A86A" stroke-width="2"/>')
    return (f'<g transform="translate({x - 50 * s:.1f},{y - h:.1f}) scale({s:.4f})">'
            f'<g id="{gid}" class="{extra_cls}"><path d="{WOMAN}" fill="{fill}"/>{t}{d}</g></g>')


def bride(x, y, h, gid):
    s = h / 300
    return (f'<g transform="translate({x - 50 * s:.1f},{y - h:.1f}) scale({s:.4f})"><g id="{gid}">'
            f'<path d="{BRIDE_VEIL}" fill="#F3E6CC" opacity="0.55"/>'
            f'<path d="{WOMAN}" fill="#EDE2CB"/>'
            f'<path d="M6 284 C40 290 60 290 94 284" fill="none" stroke="#E3AE4E" stroke-width="6"/>'
            f'<path d="M30 96 C40 110 60 110 70 96" fill="none" stroke="#E3AE4E" stroke-width="5"/>'
            f'</g></g>')


def lattice(x, y, w, h, color, sw, gid, op=1.0):
    """Mashrabiya lattice inside an arch box: diagonal grid."""
    lines = []
    step = 38
    for i in range(-int(h / step) - 2, int(w / step) + 3):
        x0 = x + i * step
        lines.append(f'M{x0} {y} L{x0 + h} {y + h}')
        lines.append(f'M{x0 + h} {y} L{x0} {y + h}')
    return (f'<path id="{gid}" d="{" ".join(lines)}" fill="none" stroke="{color}" stroke-width="{sw}" '
            f'opacity="{op}" clip-path="url(#{gid}-clip)"/>')


def arch_path(cx, top, w, h):
    l, r = cx - w / 2, cx + w / 2
    sh = w * 0.62
    return (f'M{l} {top + h} L{l} {top + sh} C{l} {top + sh * 0.35} {cx - w * 0.22} {top + 10} {cx} {top} '
            f'C{cx + w * 0.22} {top + 10} {r} {top + sh * 0.35} {r} {top + sh} L{r} {top + h} Z')


def hall(p, mode="ruin"):
    """The hall interior. Both layers are always drawn; `mode` sets which is visible at the start.
    ruin layer ids:  {p}-ruin (group), {p}-cracks, {p}-shards, {p}-shafts, {p}-debris
    gold layer ids:  {p}-gold (group), {p}-lanterns, {p}-carpet, {p}-guests
    """
    W = NOW
    wins = [(480, 150, 300, 470), (960, 120, 340, 500), (1440, 150, 300, 470)]
    clips = "".join(f'<clipPath id="{p}-{kind}{i}-clip"><path d="{arch_path(cx, t, w, h)}"/></clipPath>'
                    for i, (cx, t, w, h) in enumerate(wins) for kind in ("lat", "glat"))
    ruin_op = 1 if mode == "ruin" else 0
    gold_op = 1 if mode == "gold" else 0

    # --- ruin layer (daylight) ---
    ruin = [f'<g id="{p}-ruin" opacity="{ruin_op}">',
            f'<rect x="0" y="0" width="1920" height="780" fill="{W["wall"]}"/>',
            # pillars
            f'<rect x="150" y="0" width="90" height="780" fill="{W["shade"]}"/>',
            f'<rect x="1680" y="0" width="90" height="780" fill="{W["shade"]}"/>',
            f'<rect x="0" y="0" width="1920" height="70" fill="{W["shade"]}"/>']
    for i, (cx, t, w, h) in enumerate(wins):
        ruin.append(f'<path d="{arch_path(cx, t, w, h)}" fill="{W["sky"]}"/>')
        if i != 1:
            ruin.append(lattice(cx - w / 2, t, w, h, W["ink"], 7, f'{p}-lat{i}', 0.9))
        ruin.append(f'<path d="{arch_path(cx, t, w, h)}" fill="none" stroke="{W["ink"]}" stroke-width="12"/>')
    # broken middle lattice: only fragments
    ruin.append(f'<g id="{p}-shards">'
                f'<path d="M790 300 L860 250 L840 360 L900 330 L880 460 L790 520 Z" fill="{W["ink"]}" opacity="0.85"/>'
                f'<path d="M1130 260 L1060 300 L1100 380 L1040 420 L1130 520 Z" fill="{W["ink"]}" opacity="0.85"/>'
                f'<path d="M900 620 L960 560 L1010 620 Z" fill="{W["ink"]}" opacity="0.8"/></g>')
    ruin.append(f'<g id="{p}-cracks" fill="none" stroke="{W["ink"]}" stroke-width="4" stroke-linecap="round">'
                '<path d="M300 90 L330 170 L310 230 L350 320 L340 400"/><path d="M330 170 L380 190"/>'
                '<path d="M1600 200 L1570 280 L1610 360 L1590 470 L1620 560"/><path d="M1610 360 L1650 380"/>'
                '<path d="M700 700 L740 650 L790 690 L830 640"/>'
                '<path d="M1200 90 L1180 140 L1220 180"/></g>')
    ruin.append(f'<rect x="0" y="780" width="1920" height="300" fill="{W["floor"]}"/>')
    ruin.append(f'<g stroke="{W["ink"]}" stroke-width="3" opacity="0.45">' +
                "".join(f'<line x1="{960 + (k - 8) * 40}" y1="780" x2="{960 + (k - 8) * 260}" y2="1080"/>'
                        for k in range(17)) + '</g>')
    ruin.append(f'<g id="{p}-shafts" opacity="0.22" fill="{W["light"]}">'
                '<path d="M340 380 L620 380 L900 1080 L560 1080 Z"/>'
                '<path d="M800 330 L1120 330 L1380 1080 L980 1080 Z"/>'
                '<path d="M1300 380 L1580 380 L1820 1080 L1500 1080 Z"/></g>')
    ruin.append(f'<g id="{p}-debris" fill="{W["ink"]}" opacity="0.8">'
                '<path d="M200 860 L260 830 L300 870 L240 880 Z"/><path d="M1500 900 L1560 870 L1610 905 Z"/>'
                '<path d="M1290 840 L1320 820 L1350 845 Z"/><path d="M420 940 L470 915 L500 950 Z"/></g>')
    ruin.append('</g>')

    # --- gold layer (night wedding) ---
    T = THEN
    gold = [f'<g id="{p}-gold" opacity="{gold_op}">',
            f'<rect x="0" y="0" width="1920" height="780" fill="{T["wall"]}"/>',
            f'<rect x="150" y="0" width="90" height="780" fill="{T["deep"]}"/>',
            f'<rect x="1680" y="0" width="90" height="780" fill="{T["deep"]}"/>',
            f'<rect x="0" y="0" width="1920" height="70" fill="{T["deep"]}"/>',
            f'<path d="M0 70 L1920 70" stroke="{T["gold"]}" stroke-width="6"/>']
    for i, (cx, t, w, h) in enumerate(wins):
        gold.append(f'<path d="{arch_path(cx, t, w, h)}" fill="{T["deep"]}"/>')
        gold.append(lattice(cx - w / 2, t, w, h, T["gold"], 5, f'{p}-glat{i}', 0.75))
        gold.append(f'<path d="{arch_path(cx, t, w, h)}" fill="none" stroke="{T["gold"]}" stroke-width="10"/>')
    gold.append(f'<rect x="0" y="780" width="1920" height="300" fill="#16213A"/>')
    gold.append(f'<g id="{p}-carpet"><path d="M760 780 L1160 780 L1500 1080 L420 1080 Z" fill="#7E2621"/>'
                f'<path d="M800 790 L1120 790 L1440 1080 L480 1080 Z" fill="none" stroke="{T["gold"]}" stroke-width="5"/></g>')
    # lanterns (outer g positions, inner g swings)
    lan = [f'<g id="{p}-lanterns">']
    for k, (lx, ly) in enumerate([(330, 250), (720, 210), (1200, 210), (1590, 250)]):
        lan.append(f'<g transform="translate({lx},0)"><g id="{p}-lan{k}">'
                   f'<line x1="0" y1="0" x2="0" y2="{ly}" stroke="{T["gold"]}" stroke-width="3"/>'
                   f'<path d="M-34 {ly} L34 {ly} L46 {ly + 50} L26 {ly + 110} L-26 {ly + 110} L-46 {ly + 50} Z" fill="{T["lamp"]}"/>'
                   f'<path d="M-34 {ly} L34 {ly} L46 {ly + 50} L26 {ly + 110} L-26 {ly + 110} L-46 {ly + 50} Z" fill="none" stroke="#8A6A3A" stroke-width="5"/>'
                   f'<path d="M-20 {ly + 110} L20 {ly + 110} L0 {ly + 140} Z" fill="{T["gold"]}"/>'
                   f'</g></g>')
    lan.append('</g>')
    gold += lan
    # light pools from lanterns on the floor
    gold.append(f'<g id="{p}-pools" fill="{T["lamp"]}" opacity="0.16">'
                '<ellipse cx="330" cy="900" rx="260" ry="60"/><ellipse cx="1590" cy="900" rx="260" ry="60"/></g>')
    # guests
    fills = ["#2D3A6B", "#5B2A4A", "#1F4A48", "#6B4A1F", "#3A2D5B", "#4A1F2A", "#24425E", "#5E3A24"]
    g = [f'<g id="{p}-guests">']
    xs = [210, 380, 540, 700, 1220, 1380, 1540, 1710]
    for k, x in enumerate(xs):
        h = 330 + (k % 3) * 28
        g.append(woman(x, 900 + (k % 2) * 30, h, fills[k], f'{p}-g{k}', trim=T["gold"]))
    g.append('</g>')
    gold += g
    gold.append(f'<g id="{p}-dais"><path d="M740 780 L800 700 L1120 700 L1180 780 Z" fill="#5E1C18" '
                f'stroke="{T["gold"]}" stroke-width="5"/></g>')
    gold.append(bride(960, 720, 360, f'{p}-bride'))
    gold.append('</g>')

    return clips, "\n".join(ruin), "\n".join(gold)


def kuwait_towers(x, y, s, fill, gid):
    return (f'<g transform="translate({x},{y}) scale({s})"><g id="{gid}" fill="{fill}">'
            '<rect x="-6" y="-420" width="12" height="420"/><circle cx="0" cy="-300" r="52"/><circle cx="0" cy="-200" r="30"/>'
            '<rect x="-4" y="-480" width="8" height="70"/>'
            '<rect x="64" y="-300" width="10" height="300"/><circle cx="69" cy="-190" r="40"/>'
            '<rect x="-80" y="-170" width="8" height="170"/></g></g>')


def car(gid, fill="#22304F"):
    return (f'<g id="{gid}">'
            f'<path d="M0 60 L20 30 L70 26 L110 0 L230 0 L270 28 L340 34 L350 60 L340 80 L0 80 Z" fill="{fill}"/>'
            '<path d="M118 8 L170 8 L170 30 L96 30 Z" fill="#33405E"/><path d="M180 8 L226 8 L256 30 L180 30 Z" fill="#33405E"/>'
            f'<circle cx="80" cy="82" r="24" fill="{fill}" stroke="#33405E" stroke-width="5"/>'
            f'<circle cx="270" cy="82" r="24" fill="{fill}" stroke="#33405E" stroke-width="5"/>'
            '<path d="M0 60 L20 30 L70 26 L110 0 L230 0 L270 28 L340 34 L350 60" fill="none" stroke="#6F84AE" stroke-width="4"/>'
            '<rect x="336" y="44" width="14" height="10" fill="#F6D58E"/></g>')


def mansion(gid, lit=True, ruined=False, scale=1.0):
    """Mansion front, about 900 wide, base at y=0."""
    body = "#0A1222" if lit else "#8F7656"
    win = "#F6D58E" if lit else "#3B2E22"
    out = [f'<g id="{gid}">',
           f'<path d="M-450 0 L-450 -300 L-380 -300 L-380 -380 L380 -380 L380 -300 L450 -300 L450 0 Z" fill="{body}"/>',
           f'<path d="M-90 -380 C-90 -470 90 -470 90 -380 Z" fill="{body}"/>',
           f'<rect x="-6" y="-520" width="12" height="70" fill="{body}"/>']
    for r, wy in enumerate([-330, -200]):
        for c in range(-3, 4):
            wx = c * 110
            if ruined and (c, r) in [(-2, 0), (1, 1), (3, 0), (-3, 1)]:
                out.append(f'<path d="M{wx - 26} {wy + 70} L{wx - 26} {wy + 20} L{wx} {wy} L{wx + 26} {wy + 20} L{wx + 26} {wy + 70} Z" fill="#2A2018"/>'
                           f'<path d="M{wx - 26} {wy + 20} L{wx + 10} {wy + 50} L{wx - 10} {wy + 70}" stroke="#C9B79C" stroke-width="4" fill="none"/>')
            else:
                out.append(f'<path d="M{wx - 26} {wy + 70} L{wx - 26} {wy + 20} L{wx} {wy} L{wx + 26} {wy + 20} L{wx + 26} {wy + 70} Z" fill="{win}"/>')
    out.append(f'<path d="M-60 0 L-60 -110 C-60 -160 60 -160 60 -110 L60 0 Z" fill="{win if lit else "#2A2018"}"/>')
    if ruined:
        out.append('<path d="M250 -380 L300 -330 L340 -380 L380 -340 L380 -300 L450 -300 L450 -250 L410 -200 L450 -150 L450 0 L400 0 Z" fill="#C9B79C"/>')
        out.append('<path d="M-450 -60 C-300 -20 -200 -10 -100 0 L-450 0 Z" fill="#C9A878"/>')
        out.append('<path d="M450 -80 C300 -30 200 -10 100 0 L450 0 Z" fill="#C9A878"/>')
    out.append('</g>')
    return "\n".join(out)


def kuwait_map_paths():
    """Kuwait outline and Bubiyan in a 1920x1080 frame."""
    k = 470

    def pt(lon, lat):
        return (420 + (lon - 46.3) * k, 70 + (30.3 - lat) * k)
    main = [(46.55, 29.10), (47.70, 30.10), (47.95, 30.00), (48.00, 29.80), (47.85, 29.55), (47.70, 29.38),
            (48.00, 29.35), (48.08, 29.20), (48.20, 28.90), (48.40, 28.53), (47.70, 28.53)]
    bub = [(48.05, 29.95), (48.40, 29.85), (48.32, 29.55), (48.06, 29.74)]

    def poly(pts):
        q = [pt(*a) for a in pts]
        return "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in q) + " Z"
    city = pt(47.98, 29.37)
    return poly(main), poly(bub), city
