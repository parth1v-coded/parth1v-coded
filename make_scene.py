"""Draws assets/workspace.gif. Run: python make_scene.py"""
import math
import random
from PIL import Image, ImageDraw

W, H, SCALE, FRAMES = 320, 232, 3, 96
RUG_TOP = 204

FRAME, FRAME_HI = "#262a4a", "#3d4370"
DESK, DESK_HI, DESK_LO = "#b9a2b8", "#d6c3d4", "#7f6a8c"
BEZEL, SCREEN = "#151729", "#1c2039"
PINK, LAV, MINT, BLUE, CREAM = "#f4a9c4", "#b9a7ee", "#9fe0cd", "#93bdf5", "#fff0d6"
HOODIE, HOODIE_HI, HOODIE_LO = "#9d8fd6", "#b6a9ea", "#7a6cb4"
SKIN, SKIN_LO, HAIR, HAIR_HI = "#f2c3a7", "#d99f88", "#33254a", "#56407a"


def mix(a, b, f):
    return tuple(round(p + (q - p) * f) for p, q in zip(a, b))


def rgb(c):
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))


def frame(t):
    im = Image.new("RGB", (W, H), FRAME)
    d = ImageDraw.Draw(im)
    rng = random.Random(11)

    def box(x, y, w, h, c):
        d.rectangle([x, y, x + w - 1, y + h - 1], fill=c)

    def oval(x, y, w, h, c):
        d.ellipse([x, y, x + w - 1, y + h - 1], fill=c)

    def poly(points, c):
        d.polygon(points, fill=c)

    def limb(points, c, width):
        d.line(points, fill=c, width=width, joint="curve")
        for x, y in (points[0], points[-1]):
            oval(x - width // 2, y - width // 2, width, width, c)

    def glow(shape, color, strength):
        nonlocal im, d
        mask = Image.new("L", (W, H), 0)
        ImageDraw.Draw(mask).polygon(shape, fill=int(255 * strength))
        im = Image.composite(Image.new("RGB", (W, H), color), im, mask)
        d = ImageDraw.Draw(im)

    # ---------- sky and city behind the glass wall ----------
    stops = ["#161a3d", "#1c2049", "#232657", "#2d2d66", "#3a3575", "#4a3f84",
             "#5e4b92", "#75589c", "#8f68a4", "#a878aa"]
    for i, c in enumerate(stops):
        box(0, i * 15, W, 15, c)
    for i in range(55):
        x, y = rng.randrange(W), rng.randrange(62)
        if (t // 4 + i) % 8:
            d.point((x, y), fill="#d9dcff")
    oval(257, 15, 20, 20, "#fdf1cf")
    oval(250, 11, 18, 18, stops[1])

    for x in range(-4, W, 17):               # far skyline
        h = rng.randrange(40, 74)
        box(x, 150 - h, 15, h, "#514682")
        for wy in range(154 - h, 142, 6):
            for wx in (x + 3, x + 9):
                if rng.random() < 0.3:
                    box(wx, wy, 2, 2, "#8f7fc0")
    x = -6
    while x < W:                             # near skyline
        w, h = rng.randrange(20, 34), rng.randrange(24, 62)
        top = 150 - h
        box(x, top, w, h, "#2b2c58")
        box(x + w // 2 - 1, top - 6, 1, 6, "#2b2c58")
        box(x + w // 2 - 1, top - 7, 1, 1, PINK if t % 16 < 8 else "#5a4a78")
        for wy in range(top + 4, 146, 6):
            for wx in range(x + 3, x + w - 3, 5):
                r = rng.random()
                if r < 0.36:
                    box(wx, wy, 2, 3, [CREAM, PINK, BLUE, MINT][int(r * 100) % 4])
        x += w + 2

    for _ in range(75):                      # rain: 5px/frame over a 160px cycle loops cleanly
        rx, ry = rng.randrange(W), (rng.randrange(160) + t * 5) % 160
        d.line([(rx, ry), (rx - 1, ry + 4)], fill="#8f9bd8")

    # window frames
    for x in (0, 62, 255, 316):
        box(x, 0, 4, 150, FRAME)
        box(x + 3, 0, 1, 150, FRAME_HI)
    box(0, 42, W, 2, FRAME)
    box(0, 0, W, 5, FRAME)
    box(0, 146, W, 5, FRAME)
    box(0, 146, W, 1, FRAME_HI)

    # fairy lights and hanging plants
    wire = [(x, 6 + (x // 20 % 2) * 6) for x in range(0, W + 20, 20)]
    d.line(wire, fill="#12142a")
    for i, (x, y) in enumerate(wire):
        c = [CREAM, PINK, MINT][i % 3]
        if (i + t // 8) % 4 == 0:
            c = "#8d7f9e"
        box(x - 1, y + 1, 3, 4, c)
    for px, drop in ((30, 22), (292, 30)):
        d.line([(px, 0), (px - 8, drop)], fill="#c9bfe0")
        d.line([(px, 0), (px + 8, drop)], fill="#c9bfe0")
        for k, (dx, length) in enumerate([(-9, 20), (-4, 30), (2, 16), (7, 26)]):
            for j in range(0, length, 4):
                sway = 1 if (j > 8 and (t // 8 + k) % 4 < 2) else 0
                oval(px + dx + (j // 4 % 2) * 2 + sway - 1, drop + j + 4, 5, 4,
                     ["#6fb7a0", "#8ccfb4"][(j // 4 + k) % 2])
        poly([(px - 9, drop), (px + 9, drop), (px + 6, drop + 11), (px - 6, drop + 11)], PINK)
        box(px - 9, drop, 19, 2, "#d889a8")

    # ---------- floor and rug ----------
    box(0, 151, W, H - 151, "#3a3459")
    for y in (158, 168, 181, 196, 214):
        box(0, y, W, 1, "#2f2a4a")
    oval(52, RUG_TOP, 216, 46, "#6d6aa8")
    oval(66, 209, 188, 36, "#a89bd0")
    oval(86, 214, 148, 28, "#6d6aa8")

    # under-desk glow, legs, drawer unit, PC tower
    neon = [LAV, BLUE, MINT, PINK]
    led = neon[t // 24]
    glow([(24, 160), (296, 160), (312, RUG_TOP), (8, RUG_TOP)], rgb(led), 0.16)
    for x in (20, 32, 76, 242, 280, 290):    # soft shadows where things meet the floor
        box(x, RUG_TOP - 1, 10, 3, "#2b2746")
    box(34, RUG_TOP - 1, 44, 3, "#2b2746")
    box(246, RUG_TOP - 1, 36, 3, "#2b2746")
    for x in (22, 292):
        box(x, 156, 6, RUG_TOP - 156, DESK_LO)
    box(34, 156, 42, RUG_TOP - 156, "#5c4f78")
    for y in (158, 173, 188):
        box(38, y, 34, 13, DESK_LO)
        box(51, y + 5, 8, 2, CREAM)
    box(246, 155, 34, RUG_TOP - 155, BEZEL)
    box(249, 160, 28, RUG_TOP - 163, "#2a2d4d")
    for k, cy in enumerate((171, 190)):
        c = neon[(t // 8 + k * 2) % 4]
        d.ellipse([256, cy - 7, 270, cy + 7], outline=c, width=2)
        for a in (0, 120, 240):
            spin = a + t * 45                # 96 frames * 45deg = whole turns
            d.pieslice([258, cy - 5, 268, cy + 5], spin, spin + 50, fill=c)

    # ---------- desk ----------
    box(10, 137, 300, 13, DESK)
    box(10, 137, 300, 1, DESK_HI)
    box(10, 150, 300, 5, DESK_LO)
    box(14, 155, 292, 2, led)
    box(100, 139, 120, 10, "#54497a")        # desk mat

    # monitor light on the wall side
    glow([(70, 30), (250, 30), (274, 140), (46, 140)], (150, 170, 255), 0.07)

    # ---------- monitors ----------
    box(157, 38, 6, 100, "#0f1120")          # pole carrying the top monitor
    box(146, 136, 28, 4, "#0f1120")

    # top monitor: lo-fi sunset and music player
    box(112, 32, 96, 52, BEZEL)
    box(115, 35, 90, 46, "#3b3470")
    box(115, 52, 90, 8, "#6b4f92")
    box(115, 60, 90, 6, "#b9719f")
    oval(147, 47, 26, 26, "#ffc2a8")
    for y in (60, 65):
        box(147, y, 26, 1, "#b9719f")
    poly([(115, 68), (135, 56), (152, 68)], "#2e2a5c")
    poly([(168, 68), (188, 53), (205, 66), (205, 68)], "#2e2a5c")
    box(115, 68, 90, 13, "#1c2039")
    for i in range(14):                      # equalizer
        level = 2 + (i * 5 + (t // 2) * 3) % 8
        box(119 + i * 4, 79 - level, 2, level, [PINK, LAV, BLUE, MINT][i % 4])
    box(178, 72, 22, 2, "#4b5080")
    box(178, 72, 1 + t * 21 // FRAMES, 2, CREAM)
    for x in (183, 189, 195):
        box(x, 76, 3, 3, CREAM)

    # main monitor: code editor
    box(106, 87, 108, 48, BEZEL)
    box(109, 90, 102, 42, SCREEN)
    box(109, 90, 102, 5, "#2b3056")
    for x, c in ((112, PINK), (117, CREAM), (122, MINT)):
        box(x, 91, 3, 3, c)
    box(109, 95, 16, 37, "#232746")
    for i in range(7):
        box(112 + (i % 3), 98 + i * 5, 9 - (i % 3) * 2, 2, "#6c73a8")
    code = [(0, 24, LAV), (6, 62, MINT), (12, 34, CREAM), (12, 70, BLUE),
            (6, 20, MINT), (0, 12, LAV), (0, 52, BLUE), (6, 66, PINK)]
    typed = min(t, 30) + max(0, t - 86)      # pauses during the coffee break
    for row in range(7):
        indent, length, c = code[(typed // 5 + row) % len(code)]
        if row == 6:
            length = length * (typed % 5 + 1) // 5
            if t % 4 < 2:
                box(130 + indent + length, 127, 2, 4, "#ffffff")
        box(128 + indent, 98 + row * 5, length, 2, c)

    # vertical monitor on the left: terminal
    box(56, 52, 44, 80, BEZEL)
    box(59, 55, 38, 74, "#12172b")
    for row in range(14):
        n = (row + t // 6) % 16
        box(62, 58 + row * 5, 2, 2, MINT if n % 5 else PINK)
        box(66, 58 + row * 5, 8 + n * 11 % 23, 2, ["#5fa896", "#7d86c4"][n % 3 == 0])
    box(75, 132, 6, 6, "#0f1120")
    box(64, 137, 28, 3, "#0f1120")

    # ---------- things on the desk ----------
    # lamp (far left)
    glow([(20, 138), (46, 138), (66, 149), (11, 149)], (255, 226, 190), 0.55)
    box(18, 140, 16, 3, "#6a5f96")
    d.line([(26, 140), (17, 122), (29, 108)], fill="#6a5f96", width=2)
    poly([(24, 103), (38, 101), (43, 111), (23, 114)], PINK)
    box(29, 111, 8, 2, CREAM)
    # books with a succulent on top
    for y, w, c in ((140, 20, BLUE), (136, 17, PINK), (132, 19, MINT)):
        box(38, y, w, 4, c)
        box(38, y + 3, w, 1, "#5c4f78")
    box(43, 126, 9, 6, CREAM)
    for x, y in ((42, 122), (47, 120), (51, 123)):
        oval(x, y, 5, 5, "#6fb7a0")
    # speaker
    box(217, 114, 15, 27, "#2f3360")
    oval(221, 118, 7, 7, "#8f96d0")
    oval(219, 128, 11, 11, "#8f96d0")
    oval(222, 131, 5, 5, "#2f3360")
    # keyboard (middle hidden by the typist) and mouse
    box(114, 140, 92, 8, "#e8e2f4")
    box(114, 147, 92, 1, "#a99fd0")
    for i, x in enumerate(range(117, 203, 4)):
        for row in range(2):
            box(x + row, 142 + row * 3, 2, 2, neon[(i + t // 4) % 4])
    box(210, 141, 7, 6, "#e8e2f4")
    # cat loaf watching the city (right end of the desk)
    breathe = 1 if t % 32 < 16 else 0
    oval(272, 119 - breathe, 27, 22 + breathe, "#d8d3ea")
    oval(276, 108 - breathe, 19, 17, "#d8d3ea")
    poly([(277, 114 - breathe), (278, 104 - breathe), (284, 110 - breathe)], "#d8d3ea")
    poly([(287, 110 - breathe), (293, 104 - breathe), (294, 114 - breathe)], "#d8d3ea")
    for x in (281, 285, 289):
        box(x, 111 - breathe, 2, 4, "#a79fc8")
    flick = (0, 1, 3, 1)[t // 8 % 4]
    limb([(294, 138), (303, 141), (305, 149 + flick)], "#a79fc8", 4)

    # ---------- coffee timeline ----------
    # 0-29 type, 30-37 reach, 38-48 lift, 49-65 sip, 66-77 set down, 78-85 return, 86-95 type
    def smooth(start, end):                  # eased 0..1 progress between two frames
        f = min(1, max(0, (t - start) / (end - start)))
        return f * f * (3 - 2 * f)

    def blend(a, b, f):
        return tuple(p + (q - p) * f for p, q in zip(a, b))

    def curve(a, bend, b, f):                # quadratic bezier, so the arm moves in arcs
        return blend(blend(a, bend, f), blend(bend, b, f), f)

    rest, near, lips = (236, 137), (192, 118), (184, 118)    # mug centre positions
    lift_bend, reach_bend = (224, 108), (214, 130)
    type_hand, type_elbow = (183, 142), (193, 156)
    grip_hand, grip_elbow, drink_elbow = (rest[0] + 8, rest[1]), (212, 151), (207, 141)

    mug, angle = rest, 0                     # angle: degrees the mug tips toward the face
    if 38 <= t < 49:
        mug, angle = curve(rest, lift_bend, near, smooth(38, 49)), 30 * smooth(43, 49)
    elif 49 <= t < 53:
        mug, angle = blend(near, lips, smooth(49, 53)), 30 + 30 * smooth(49, 53)
    elif 53 <= t < 62:
        mug, angle = lips, 60 + 12 * smooth(53, 58)
    elif 62 <= t < 66:
        mug, angle = blend(lips, near, smooth(62, 66)), 72 - 42 * smooth(62, 66)
    elif 66 <= t < 78:
        mug, angle = curve(near, lift_bend, rest, smooth(66, 77)), 30 - 30 * smooth(66, 72)
    tip = 1 if 54 <= t < 62 else 0           # head tips back mid-sip, mug goes with it
    mug = (mug[0] - tip, mug[1] - tip)
    holding = 38 <= t < 78
    typing_now = t < 30 or t >= 86
    tap = (t // 2) % 2 if typing_now else 0

    if typing_now:
        hand = (type_hand[0], type_hand[1] - tap)
        elbow = (type_elbow[0], type_elbow[1] - (1 - tap))
    elif t < 38:                             # reach
        f = smooth(29, 36)
        hand = curve(type_hand, reach_bend, grip_hand, f)
        elbow = blend(type_elbow, grip_elbow, f)
    elif holding:                            # hand slides from handle to body as the mug tips
        f = min(1, angle / 60)
        hand = (mug[0] + 8 - 2 * f, mug[1] + 4 * f)
        lifted = smooth(38, 49) if t < 66 else 1 - smooth(66, 77)
        elbow = blend(grip_elbow, drink_elbow, lifted)
    else:                                    # back to the keyboard
        f = smooth(78, 86)
        hand = curve(grip_hand, reach_bend, type_hand, f)
        elbow = blend(grip_elbow, type_elbow, f)

    # coaster
    box(228, 143, 18, 3, "#6d5f8f")

    def draw_mug(cx, cy, degrees):
        a = math.radians(degrees)

        def at(u, v):                        # u: across the mug, v: toward the rim
            return (round(cx + u * math.cos(a) - v * math.sin(a)),
                    round(cy - u * math.sin(a) - v * math.cos(a)))

        if not holding:                      # once held, the handle is under the fingers
            d.line([at(5, 3), at(9, 3), at(9, -3), at(5, -3)], fill=PINK, width=2)
        poly([at(-6, -6), at(6, -6), at(6, 6), at(-6, 6)], PINK)
        poly([at(3, -6), at(6, -6), at(6, 6), at(3, 6)], "#e394b4")
        poly([at(-6, -6), at(6, -6), at(6, -4), at(-6, -4)], "#d889a8")
        d.line([at(-4, -2), at(-4, 2)], fill="#ffd3e3")
        poly([at(-6, 4), at(6, 4), at(6, 6), at(-6, 6)],
             "#6b4150" if degrees < 15 else "#ffd3e3")
        if holding:
            d.polygon([at(-6, -6), at(6, -6), at(6, 6), at(-6, 6)], outline="#8e4f74")

    if not holding:
        draw_mug(*rest, 0)
        for k in range(3):                   # steam
            rise = (t + k * 5) % 16
            sx = rest[0] - 4 + k * 3 + (rise // 4) % 2
            box(sx, rest[1] - 9 - rise, 1, 2, "#f1ecff" if rise < 10 else "#a99fd0")

    # ---------- the developer, seen from behind ----------
    # right arm and mug are drawn first: they are beyond the head and torso,
    # so the face hides whatever part of the rim reaches past the lips
    shoulder = (176, 136)
    hand = (round(hand[0]), round(hand[1]))
    elbow = (round(elbow[0]), round(elbow[1]))
    dx, dy = elbow[0] - hand[0], elbow[1] - hand[1]
    span = math.hypot(dx, dy) or 1
    wrist = (round(hand[0] + 3 * dx / span), round(hand[1] + 3 * dy / span))
    limb([shoulder, elbow, wrist], HOODIE_LO, 13)
    limb([shoulder, elbow, wrist], HOODIE, 10)
    if holding:
        draw_mug(*mug, angle)
    oval(hand[0] - 4, hand[1] - 4, 8, 8, SKIN)
    if 36 <= t < 79:                         # finger creases
        box(hand[0] - 3, hand[1] - 1, 5, 1, SKIN_LO)

    # left arm: forearm and hand disappear in front of the body
    limb([(142, 136), (127, 157 - tap), (137, 143)], HOODIE_LO, 12)
    limb([(142, 136), (127, 157 - tap), (137, 143)], HOODIE, 9)

    # torso
    poly([(145, 126), (175, 126), (186, 135), (183, 188), (137, 188), (134, 135)], HOODIE)
    oval(133, 126, 22, 18, HOODIE)
    oval(165, 126, 22, 18, HOODIE)
    box(154, 122, 12, 8, SKIN_LO)            # neck

    # head: back view -> quarter turn -> profile (facing right) while drinking
    turn = 0 if t < 41 or t >= 75 else 1 if t < 45 or t >= 71 else 2
    hx, hy = 146 - tip - (1 if turn == 2 else 0), 97 - tip

    def head(points, c):
        poly([(hx + x, hy + y) for x, y in points], c)

    if turn == 2:
        head([(16, 9), (28, 10), (32, 13), (31, 15), (32, 16), (35, 19), (34, 20), (32, 21),
              (32, 22), (31, 23), (32, 24), (31, 25), (30, 27), (26, 29), (18, 28),
              (14, 20)], SKIN)
        head([(1, 12), (3, 6), (9, 1), (17, -1), (25, 1), (30, 5), (32, 11), (27, 11),
              (23, 13), (21, 17), (20, 23), (16, 27), (9, 28), (4, 24),
              (1, 19)], HAIR)
        if 50 <= t < 68:                     # eyes closed, enjoying it
            box(hx + 26, hy + 15, 4, 1, HAIR)
        else:
            box(hx + 28, hy + 14, 2, 3, HAIR)
        box(hx + 24, hy + 19, 4, 2, "#ee9f9f")
    else:
        if turn == 0:
            for x in (hx, hx + 25):
                oval(x, hy + 14, 5, 8, SKIN)     # ears
        oval(hx, hy, 29, 29, HAIR)
        if turn == 1:                        # a sliver of cheek and nose comes into view
            head([(24, 10), (28, 12), (30, 16), (30, 18), (32, 20), (30, 21), (30, 24),
                  (27, 27), (22, 27), (23, 18)], SKIN)
        for x, y in ((7, 27), (13, 28), (18, 26)):
            head([(x - 2, y - 2), (x + 3, y - 2), (x, y + 3)], HAIR)
    oval(hx + 5, hy + 3, 15, 7, HAIR_HI)
    oval(hx + 6, hy + 6, 16, 8, HAIR)
    # headphones
    if turn == 2:
        d.line([(hx + 17, hy + 11), (hx + 16, hy + 3), (hx + 12, hy - 2), (hx + 7, hy)],
               fill="#e8e2f4", width=3, joint="curve")
        cups = [12]
    else:
        d.arc([hx - 2, hy - 4, hx + 30, hy + 28], 190, 350, fill="#e8e2f4", width=3)
        cups = [-4, 24] if turn == 0 else [-3, 18]
    for x in cups:
        oval(hx + x, hy + 9, 10 if turn == 2 else 9, 15, "#e8e2f4")
        oval(hx + x + 2, hy + 12, 6 if turn == 2 else 5, 9, PINK)

    # hood
    oval(144, 126, 32, 18, HOODIE_LO)
    oval(147, 126, 26, 13, HOODIE_HI)

    # legs: knees about hip-width apart, shins nearly straight down
    for side in (-1, 1):
        hip, knee, ankle = (160 + side * 13, 187), (160 + side * 18, 196), (160 + side * 17, 211)
        limb([hip, knee], "#46649a", 15)
        limb([knee, ankle], "#46649a", 13)
        limb([hip, knee], "#6286bd", 11)
        limb([knee, ankle], "#6286bd", 9)
        box(ankle[0] - 5, 209, 11, 3, "#46649a")                  # trouser cuff
        left = ankle[0] - 7 + side
        d.rounded_rectangle([left, 211, left + 14, 218], radius=3, fill="#f2ecff")
        box(left + 1, 218, 13, 2, "#d889a8")                      # sole
        box(left + 5, 212, 4, 3, PINK)                            # heel tab

    # chair: wheels rest level with the centre of the rug
    box(157, 196, 7, 22, "#20223c")
    box(158, 196, 2, 22, "#3d4370")
    box(148, 194, 25, 6, "#20223c")
    for end in ((137, 222), (183, 222), (160, 224)):
        d.line([(160, 216), end], fill="#20223c", width=3)
        oval(end[0] - 3, end[1] - 2, 7, 6, "#12142a")
    d.rounded_rectangle([138, 146, 182, 190], radius=11, fill="#5b8f9e")
    d.rounded_rectangle([142, 150, 178, 184], radius=8, fill="#6ea9b4")
    box(159, 153, 2, 28, "#5b8f9e")
    for x in (128, 183):
        box(x, 167, 10, 4, "#20223c")
        box(x + 3, 171, 4, 18, "#20223c")
    d.rounded_rectangle([130, 185, 190, 196], radius=4, fill="#4a7684")
    box(133, 186, 54, 2, "#6ea9b4")

    # ---------- foreground: big floor plants, pots cut off by the frame ----------
    for base, side in ((13, 1), (307, -1)):
        for k, (dx, dy) in enumerate([(-13, -48), (2, -60), (15, -40), (-5, -31), (18, -19),
                                      (-16, -21)]):
            sway = 1 if (t // 16 + k) % 2 else 0
            tip_x, tip_y = base + dx * side + sway, 208 + dy
            d.line([(base, 210), (tip_x, tip_y)], fill="#3f7a6e", width=2)
            oval(tip_x - 10, tip_y - 6, 21, 14, ["#5fa893", "#79c2a8", "#4b8f7f"][k % 3])
        poly([(base - 17, 207), (base + 17, 207), (base + 11, 258), (base - 11, 258)], LAV)
        box(base - 19, 203, 39, 6, "#8f7ec8")

    return im.resize((W * SCALE, H * SCALE), Image.NEAREST)


frames = [frame(t) for t in range(FRAMES)]

# one shared palette so flat areas don't shimmer between frames
strip = Image.new("RGB", (W * SCALE, H * SCALE * 4))
for i, t in enumerate((0, 34, 57, 80)):
    strip.paste(frames[t], (0, i * H * SCALE))
palette = strip.quantize(colors=255, dither=Image.Dither.NONE)
indexed = [f.quantize(palette=palette, dither=Image.Dither.NONE) for f in frames]
indexed[0].save("assets/workspace.gif", save_all=True, append_images=indexed[1:],
                duration=100, loop=0, optimize=True)

with Image.open("assets/workspace.gif") as gif:     # self-check
    assert gif.size == (W * SCALE, H * SCALE) and gif.n_frames > 1

sheet = Image.new("RGB", (W * SCALE * 2, H * SCALE * 2))             # key poses, for review
for i, t in enumerate((10, 44, 57, 72)):
    sheet.paste(frames[t], ((i % 2) * W * SCALE, (i // 2) * H * SCALE))
sheet.save("preview.png")
frames[10].save("preview_full.png")
