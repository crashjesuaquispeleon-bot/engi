"""Original PS1-style characters: lofted low-poly bodies, each with a hand-painted 256x256 atlas.

The budget is close to the era's: 800 to 900 triangles a character, one atlas of at most 256 colours, shading
painted into the texture, and limbs as separate rigid parts that turn about their joints.
"""
import math
import random

from PIL import Image, ImageDraw

from art import Mesh

SIZE = 256
# atlas regions (left, top, right, bottom)
HEAD = (0, 0, 160, 80)
HAIR = (160, 0, 208, 48)
SKIN = (208, 0, 256, 40)
GEAR = (160, 48, 256, 80)
TORSO = (0, 80, 160, 176)
PELVIS = (0, 176, 160, 200)
ARM = (160, 80, 208, 176)
LEG = (208, 80, 256, 200)
SHOE = (160, 176, 208, 208)
METAL = (0, 200, 64, 232)

HIP = (0.15, 0.88)       # |x|, y of the leg joints
SHOULDER = (0.37, 1.47)  # of the arm joints

LOOKS = {
    "hero": dict(skin=(222, 164, 120), hair=(104, 58, 30), top=(52, 124, 84), shirt=(226, 214, 180),
                 pants=(78, 70, 112), shoe=(96, 56, 34), gear=(150, 100, 52), hat=(214, 170, 44), width=1.0),
    "officer": dict(skin=(214, 160, 122), hair=(74, 50, 34), top=(44, 60, 96), shirt=(92, 104, 128),
                    pants=(40, 48, 74), shoe=(30, 28, 32), gear=(58, 62, 70), hat=None, width=1.04),
    "survivor": dict(skin=(232, 180, 142), hair=(158, 72, 36), top=(132, 34, 50), shirt=(36, 34, 42),
                     pants=(52, 70, 104), shoe=(44, 34, 32), gear=(176, 148, 96), hat=None, width=0.9),
    "creature": dict(skin=(138, 146, 112), hair=(60, 56, 46), top=(82, 70, 48), shirt=(120, 112, 92),
                     pants=(60, 58, 62), shoe=(52, 40, 32), gear=(92, 40, 34), hat=None, width=1.06),
}


# ---------------------------------------------------------------- painting ---

def _mix(colour, factor):
    return tuple(max(0, min(255, int(c * factor))) for c in colour)


def _cloth(img, rect, colour, seed, folds=4, grain=7):
    """Cylinder shading (darker at the sides and bottom), soft folds and grain, painted in."""
    rnd = random.Random(seed)
    x0, y0, x1, y1 = rect
    px = img.load()
    waves = [(rnd.random(), rnd.random() * 6.3, rnd.uniform(3, 9)) for _ in range(folds)]
    for y in range(y0, y1):
        v = (y - y0) / max(1, y1 - y0 - 1)
        for x in range(x0, x1):
            u = (x - x0) / max(1, x1 - x0 - 1)
            shade = 0.80 + 0.30 * math.cos((u - 0.5) * math.tau * 0.8) - 0.16 * v
            for centre, phase, length in waves:
                bend = centre + 0.04 * math.sin(v * length + phase)
                shade += 0.09 * math.exp(-((u - bend) / 0.025) ** 2) - 0.08 * math.exp(-((u - bend - 0.03) / 0.02) ** 2)
            n = rnd.randint(-grain, grain)
            px[x, y] = tuple(max(0, min(255, int(c * shade) + n)) for c in colour)


def _box(d, rect, x, y, w, h, fill):
    d.rectangle([rect[0] + x, rect[1] + y, rect[0] + x + w - 1, rect[1] + y + h - 1], fill=fill)


def _line(d, rect, points, fill, width=1):
    d.line([(rect[0] + x, rect[1] + y) for x, y in points], fill=fill, width=width)


def _face(img, d, look, kind):
    skin, hair = look["skin"], look["hair"]
    _cloth(img, HEAD, skin, 11, folds=0, grain=4)
    dark, light = _mix(skin, 0.68), _mix(skin, 1.14)
    cx = 80  # the front of the head
    for side in (-1, 1):
        ex = cx + side * 11
        _box(d, HEAD, ex - 7, 33, 14, 7, _mix(skin, 0.82))              # eye socket
        _box(d, HEAD, ex - 5, 35, 10, 4, (216, 208, 196))
        iris = (150, 30, 24) if kind == "creature" else (62, 96, 130) if kind == "survivor" else (70, 48, 30)
        _box(d, HEAD, ex - 2, 35, 4, 4, iris)
        _box(d, HEAD, ex - 1, 36, 2, 2, (16, 12, 12))
        _line(d, HEAD, [(ex - 5, 34), (ex + 5, 34)], _mix(skin, 0.45))
        _line(d, HEAD, [(ex - 6 * side, 31), (ex + 6 * side, 30)], _mix(hair, 0.8), 2)
        _box(d, HEAD, ex - 5 + side * 4, 43, 8, 6, _mix(skin, 0.92))    # cheek
        ear = cx + side * 40
        _box(d, HEAD, ear - 4, 33, 8, 14, dark)
        _box(d, HEAD, ear - 2, 36, 4, 8, skin)
    _line(d, HEAD, [(cx - 2, 36), (cx - 3, 49), (cx + 3, 49)], dark)     # nose
    _line(d, HEAD, [(cx + 1, 37), (cx + 1, 47)], light)
    lips = (160, 60, 66) if kind == "survivor" else _mix(skin, 0.62)
    _box(d, HEAD, cx - 8, 57, 16, 2, _mix(lips, 0.7))
    _box(d, HEAD, cx - 6, 59, 12, 2, lips)
    _line(d, HEAD, [(cx - 4, 65), (cx + 4, 65)], dark)                   # chin
    if kind == "creature":
        rnd = random.Random(31)
        _box(d, HEAD, cx - 10, 55, 20, 9, (44, 10, 10))
        for x in range(cx - 8, cx + 9, 4):
            _box(d, HEAD, x, 56, 2, 3, (200, 190, 150))
        for _ in range(26):
            x, y = rnd.randrange(10, 148), rnd.randrange(14, 76)
            _box(d, HEAD, x, y, rnd.randint(2, 6), rnd.randint(1, 4), rnd.choice([(92, 36, 32), (96, 108, 76), (70, 40, 44)]))
        for x in (cx - 5, cx + 3, cx + 12):
            _line(d, HEAD, [(x, 62), (x + 1, 74)], (96, 16, 14), 2)
    if kind == "officer":
        rnd = random.Random(4)
        for _ in range(90):  # stubble
            d.point((rnd.randrange(cx - 18, cx + 18), rnd.randrange(52, 72)), fill=_mix(skin, 0.72))
    # hair: a fringe on the forehead, the whole back of the head
    rnd = random.Random(19)
    for x in range(160):
        side = abs(x - cx)
        if kind == "creature":
            depth = rnd.randint(4, 20) if side > 18 or x % 7 == 0 else rnd.randint(0, 5)
        elif side < 24:
            depth = 17 + (x * 7 % 11) // 2 - (5 if kind == "survivor" and x > cx + 4 else 0)
        elif side < 38:
            depth = 30 if kind != "survivor" else 62
        else:
            depth = 56 if kind != "survivor" else 78
        for y in range(depth):
            strand = 0.78 + 0.4 * ((x * 13 + y // 5) % 7) / 7 - 0.002 * y
            img.putpixel((HEAD[0] + x, HEAD[1] + y), _mix(hair, strand))


def _torso(img, d, look, kind):
    top, shirt, gear = look["top"], look["shirt"], look["gear"]
    _cloth(img, TORSO, top, 23, folds=7)
    cx = 80
    line, light = _mix(top, 0.55), _mix(top, 1.3)
    for x in (40, 120):  # side seams
        _line(d, TORSO, [(x, 4), (x, 95)], line)
    if kind in ("hero", "survivor", "creature"):
        d.polygon([(cx - 17, TORSO[1]), (cx + 17, TORSO[1]), (cx, TORSO[1] + 34)], fill=shirt)
        d.polygon([(cx - 9, TORSO[1]), (cx + 9, TORSO[1]), (cx, TORSO[1] + 13)], fill=look["skin"])
        for side in (-1, 1):  # lapels
            d.polygon([(cx + side * 22, TORSO[1]), (cx + side * 14, TORSO[1] + 1), (cx + side, TORSO[1] + 36),
                       (cx + side * 12, TORSO[1] + 24)], fill=light, outline=line)
        _line(d, TORSO, [(cx, 34), (cx, 95)], line, 2)
        for y in (46, 60, 74):
            _box(d, TORSO, cx + 3, y, 3, 3, (196, 176, 110))
        for side in (-1, 1):  # pockets with flaps
            x = cx + side * 24 - 10
            _box(d, TORSO, x, 60, 20, 18, _mix(top, 0.86))
            _box(d, TORSO, x, 58, 20, 5, light)
            _box(d, TORSO, x + 9, 61, 2, 2, line)
    if kind == "officer":
        d.polygon([(cx - 14, TORSO[1]), (cx + 14, TORSO[1]), (cx, TORSO[1] + 14)], fill=shirt)
        _box(d, TORSO, cx - 30, 20, 60, 66, gear)                          # tactical vest
        for x in (cx - 30, cx + 20):
            _box(d, TORSO, x, 0, 10, 24, _mix(gear, 0.8))                  # straps
        _line(d, TORSO, [(cx, 20), (cx, 86)], _mix(gear, 0.5), 2)
        for x in (cx - 27, cx - 13, cx + 4, cx + 18):
            _box(d, TORSO, x, 58, 10, 20, _mix(gear, 1.25))                # magazine pouches
            _box(d, TORSO, x, 58, 10, 5, _mix(gear, 0.7))
        _box(d, TORSO, cx + 8, 28, 16, 10, (196, 164, 64))
        _box(d, TORSO, cx + 10, 31, 12, 2, (90, 70, 30))
        _box(d, TORSO, cx - 24, 30, 12, 20, (28, 30, 34))                  # radio
        _box(d, TORSO, cx - 22, 24, 2, 6, (28, 30, 34))
        for x in (0, 134):  # back panel, with its stencil bars
            _box(d, TORSO, x, 20, 26, 66, gear)
        for y in (32, 40):
            _box(d, TORSO, 4, y, 18, 4, (210, 210, 200))
            _box(d, TORSO, 138, y, 18, 4, (210, 210, 200))
    if kind == "hero":
        for side in (-1, 1):  # backpack straps
            _box(d, TORSO, cx + side * 27 - 3, 0, 6, 62, gear)
            _box(d, TORSO, cx + side * 27 - 4, 38, 8, 6, (206, 186, 120))
    if kind == "creature":
        rnd = random.Random(41)
        for _ in range(34):
            x, y = rnd.randrange(TORSO[0] + 2, TORSO[2] - 12), rnd.randrange(TORSO[1] + 6, TORSO[3] - 12)
            colour = rnd.choice([(96, 24, 20), (70, 18, 16), (44, 36, 24), look["skin"]])
            d.polygon([(x, y), (x + rnd.randint(3, 11), y + rnd.randint(-3, 4)), (x + rnd.randint(0, 7), y + rnd.randint(4, 12))], fill=colour)


def _limbs(img, d, look, kind):
    skin, top, pants, shoe = look["skin"], look["top"], look["pants"], look["shoe"]
    # arm: shoulder at the top, wrist at the bottom
    sleeve_end = 58 if kind == "hero" else 96
    _cloth(img, ARM, top, 51)
    _line(d, ARM, [(2, 10), (46, 10)], _mix(top, 0.6))
    _line(d, ARM, [(8, 46), (24, 52), (40, 45)], _mix(top, 0.62), 2)  # elbow crease
    if sleeve_end < 96:
        _cloth(img, (ARM[0], ARM[1] + sleeve_end, ARM[2], ARM[3]), skin, 52, folds=0, grain=4)
        _box(d, ARM, 0, sleeve_end - 6, 48, 7, _mix(top, 1.25))
    else:
        _box(d, ARM, 0, 86, 48, 10, _mix(top, 0.72))
    # leg: hip at the top, ankle at the bottom
    _cloth(img, LEG, pants, 61)
    for x in (12, 36):
        _line(d, LEG, [(x, 0), (x, 119)], _mix(pants, 0.7))
    _line(d, LEG, [(12, 60), (24, 66), (36, 59)], _mix(pants, 0.6), 2)
    _box(d, LEG, 15, 10, 18, 22, _mix(pants, 0.84))
    _box(d, LEG, 15, 10, 18, 4, _mix(pants, 1.25))
    _box(d, LEG, 0, 110, 48, 10, _mix(pants, 0.7))
    if kind == "officer":
        _box(d, LEG, 6, 48, 36, 16, (46, 48, 54))  # knee pad
        _box(d, LEG, 10, 52, 28, 8, (74, 76, 84))
    if kind == "creature":
        rnd = random.Random(77)
        for _ in range(14):
            x, y = rnd.randrange(LEG[0] + 2, LEG[2] - 10), rnd.randrange(LEG[1] + 4, LEG[3] - 12)
            d.polygon([(x, y), (x + 8, y + 2), (x + 3, y + 10)], fill=rnd.choice([(84, 24, 20), look["skin"], (34, 30, 28)]))
    # shoes: sole at the bottom, laces in front
    _cloth(img, SHOE, shoe, 71, folds=2)
    _box(d, SHOE, 0, 24, 48, 8, _mix(shoe, 0.45))
    for y in (6, 11, 16):
        _line(d, SHOE, [(19, y), (29, y + 3)], (196, 188, 160))


def atlas(kind):
    look = LOOKS[kind]
    img = Image.new("RGB", (SIZE, SIZE), _mix(look["top"], 0.6))
    d = ImageDraw.Draw(img)
    _face(img, d, look, kind)
    _cloth(img, HAIR, look["hat"] or look["hair"], 13, folds=9, grain=10)
    _cloth(img, SKIN, look["skin"], 17, folds=0, grain=4)
    for x in (12, 23, 34):  # fingers
        _line(d, SKIN, [(x, 20), (x, 39)], _mix(look["skin"], 0.62))
    if kind == "officer":
        _cloth(img, SKIN, (40, 40, 46), 18)  # gloves
        for x in (12, 23, 34):
            _line(d, SKIN, [(x, 20), (x, 39)], (16, 16, 18))
    _cloth(img, GEAR, look["gear"], 29, folds=3)
    _box(d, GEAR, 8, 6, 80, 8, _mix(look["gear"], 0.65))
    _box(d, GEAR, 42, 8, 12, 14, (200, 180, 110))
    _torso(img, d, look, kind)
    _cloth(img, PELVIS, look["pants"], 37)
    _box(d, PELVIS, 0, 0, 160, 8, _mix(look["shoe"], 0.8))     # belt
    _box(d, PELVIS, 73, 0, 14, 8, (206, 178, 90))
    _box(d, PELVIS, 77, 2, 6, 4, (110, 90, 40))
    for x in range(6, 160, 22):
        _box(d, PELVIS, x, 0, 3, 9, _mix(look["pants"], 0.8))
    _limbs(img, d, look, kind)
    _cloth(img, METAL, (110, 116, 128), 91, folds=5, grain=9)
    _box(d, METAL, 0, 2, 64, 3, (190, 196, 210))
    # one 8-bit CLUT, as the console's textures
    return img.quantize(256, method=Image.MEDIANCUT, dither=Image.NONE).convert("RGB")


# ---------------------------------------------------------------- geometry ---

def _sub(a, b):
    return tuple(i - j for i, j in zip(a, b))


def _cross(a, b):
    return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])


def _unit(a):
    length = math.sqrt(sum(i * i for i in a)) or 1.0
    return tuple(i / length for i in a)


def _uv(rect, u, v):
    """v 0 is the bottom of the region; half a texel in from the edges, no bleeding"""
    x = rect[0] + 0.5 + u * (rect[2] - rect[0] - 1)
    y = rect[3] - 0.5 - v * (rect[3] - rect[1] - 1)
    return x / SIZE, 1.0 - y / SIZE


def loft(mesh, rings, rect, sides=8, v=(0.0, 1.0), caps=(True, True)):
    """A tube through rings (centre, radius across, radius front to back), listed bottom to top
    (or front to back). u goes once around, 0.5 at the front (-Z)."""
    centres = [r[0] for r in rings]
    lengths = [0.0]
    for a, b in zip(centres, centres[1:]):
        lengths.append(lengths[-1] + math.dist(a, b))
    loops = []
    for i, (c, rx, rz) in enumerate(rings):
        tangent = _unit(_sub(centres[min(i + 1, len(rings) - 1)], centres[max(i - 1, 0)]))
        side = _sub((1.0, 0.0, 0.0), tuple(tangent[0] * t for t in tangent))
        side = _unit(side)
        front = _cross(side, tangent)
        loops.append([tuple(c[k] + side[k] * math.sin(math.tau * j / sides) * rx
                            + front[k] * math.cos(math.tau * j / sides) * rz for k in range(3)) for j in range(sides)])
    heights = [v[0] + (v[1] - v[0]) * length / (lengths[-1] or 1.0) for length in lengths]
    for i in range(len(rings) - 1):
        for j in range(sides):
            k = (j + 1) % sides
            u0, u1 = j / sides, (j + 1) / sides
            pts = [loops[i][j], loops[i][k], loops[i + 1][k], loops[i + 1][j]]
            uvs = [_uv(rect, u0, heights[i]), _uv(rect, u1, heights[i]), _uv(rect, u1, heights[i + 1]), _uv(rect, u0, heights[i + 1])]
            mesh.poly(pts, uvs)
    for end, enabled in zip((0, -1), caps):
        if not enabled:
            continue
        centre = centres[end]
        for j in range(sides):
            k = (j + 1) % sides
            a, b = loops[end][j], loops[end][k]
            pts = [centre, b, a] if end == 0 else [centre, a, b]
            at = heights[end]
            mesh.poly(pts, [_uv(rect, 0.5, at), _uv(rect, j / sides, at), _uv(rect, k / sides, at)])
    return mesh


def patch(mesh, a, b, c, d, rect):
    """a flat quad showing a whole region; a b c d counter-clockwise from the bottom left"""
    return mesh.poly([a, b, c, d], [_uv(rect, 0, 0), _uv(rect, 1, 0), _uv(rect, 1, 1), _uv(rect, 0, 1)])


def body(kind):
    w = LOOKS[kind]["width"]
    m = Mesh()
    lean = -0.14 if kind == "creature" else 0.0  # the creature hunches forward
    waist = 0.82 if kind == "survivor" else 1.0
    loft(m, [((0, 0.84, 0), 0.19 * w, 0.13), ((0, 0.93, 0), 0.235 * w, 0.15), ((0, 1.02, 0), 0.215 * w * waist, 0.13)],
         PELVIS, 8, caps=(True, False))
    loft(m, [((0, 1.02, 0), 0.215 * w * waist, 0.13), ((0, 1.12, lean * 0.2), 0.22 * w * waist, 0.135),
             ((0, 1.24, lean * 0.4), 0.265 * w, 0.165), ((0, 1.37, lean * 0.6), 0.305 * w, 0.18),
             ((0, 1.47, lean * 0.8), 0.31 * w, 0.155), ((0, 1.54, lean), 0.17 * w, 0.11)], TORSO, 8, caps=(False, True))
    loft(m, [((0, 1.51, lean), 0.082, 0.08), ((0, 1.62, lean * 1.1), 0.075, 0.075)], SKIN, 6, caps=(False, False))
    z = lean * 1.2
    loft(m, [((0, 1.575, z - 0.035), 0.062, 0.07), ((0, 1.625, z - 0.015), 0.122, 0.128), ((0, 1.70, z), 0.147, 0.152),
             ((0, 1.78, z + 0.004), 0.158, 0.165), ((0, 1.86, z + 0.008), 0.152, 0.162), ((0, 1.93, z + 0.012), 0.118, 0.13),
             ((0, 1.955, z + 0.012), 0.05, 0.06)], HEAD, 10)
    # the nose sticks out of the painted one
    tip, up = (0, 1.708, z - 0.19), (0, 1.77, z - 0.158)
    left, right, under = (0.028, 1.70, z - 0.148), (-0.028, 1.70, z - 0.148), (0, 1.695, z - 0.15)
    for a, b, c in ((up, left, tip), (up, tip, right), (tip, left, under), (tip, under, right)):
        m.poly([a, b, c], [_uv(SKIN, 0.5, 0.9), _uv(SKIN, 0.2, 0.6), _uv(SKIN, 0.8, 0.6)])
    if kind == "hero":
        loft(m, [((0, 1.88, 0.0), 0.172, 0.18), ((0, 1.95, 0.01), 0.15, 0.158), ((0, 2.01, 0.015), 0.07, 0.08)], HAIR, 8)
        loft(m, [((0, 1.882, -0.26), 0.07, 0.012), ((0, 1.885, -0.15), 0.12, 0.016)], HAIR, 4)  # peak
        loft(m, [((0, 1.07, 0.22), 0.17, 0.09), ((0, 1.2, 0.245), 0.2, 0.11), ((0, 1.4, 0.23), 0.19, 0.095),
                 ((0, 1.47, 0.2), 0.12, 0.06)], GEAR, 6)  # backpack
        loft(m, [((0, 1.45, 0.2), 0.24, 0.05), ((0, 1.53, 0.2), 0.23, 0.05)], GEAR, 5)  # bedroll
    else:
        loft(m, [((0, 1.86, z + 0.02), 0.163, 0.17), ((0, 1.94, z + 0.025), 0.13, 0.142), ((0, 1.985, z + 0.02), 0.05, 0.06)],
             HAIR, 8, caps=(False, True))
    if kind == "survivor":
        loft(m, [((0, 1.42, 0.2), 0.025, 0.025), ((0, 1.6, 0.23), 0.075, 0.062), ((0, 1.76, 0.215), 0.085, 0.07),
                 ((0, 1.85, 0.16), 0.055, 0.05)], HAIR, 6)  # ponytail
        loft(m, [((0, 1.0, 0.0), 0.2, 0.145), ((0, 1.05, 0.0), 0.19, 0.14)], GEAR, 8, caps=(False, False))
    if kind == "officer":
        for side in (-1, 1):  # shoulder pads and belt pouches
            loft(m, [((side * 0.26, 1.45, 0), 0.085, 0.12), ((side * 0.25, 1.53, 0), 0.06, 0.095)], GEAR, 6)
            loft(m, [((side * 0.2, 0.9, -0.14), 0.05, 0.035), ((side * 0.2, 1.01, -0.14), 0.05, 0.035)], GEAR, 4)
        loft(m, [((0.25, 0.7, 0), 0.04, 0.06), ((0.255, 0.93, 0.01), 0.055, 0.085)], METAL, 4)  # holster
    return m


def leg(kind, side):
    w = LOOKS[kind]["width"]
    m = Mesh()
    loft(m, [((0, -0.78, 0.005), 0.075 * w, 0.085), ((0, -0.62, 0.012), 0.092 * w, 0.105), ((0, -0.46, 0.0), 0.08 * w, 0.09),
             ((0, -0.40, -0.006), 0.088 * w, 0.098), ((0, -0.2, 0.0), 0.11 * w, 0.12), ((0, 0.02, 0.0), 0.125 * w, 0.13)],
         LEG, 6)
    loft(m, [((0, -0.875, -0.055), 0.092, 0.17), ((0, -0.82, -0.05), 0.095, 0.165), ((0, -0.775, -0.012), 0.085, 0.115),
             ((0, -0.70, 0.005), 0.082, 0.092)], SHOE, 6)
    return m


def _hand(m, wrist, direction):
    """a mitten with a thumb, as the era's hands"""
    at = lambda f: tuple(wrist[k] + direction[k] * f for k in range(3))
    thin = (0.032, 0.056) if direction[1] else (0.056, 0.032)
    rings = [(at(0.15), thin[0] * 0.6, thin[1] * 0.6), (at(0.09), thin[0], thin[1] * 1.05), (at(0.0), thin[0] * 0.9, thin[1] * 0.75)]
    loft(m, rings, SKIN, 5)
    base = at(0.04)
    loft(m, [((base[0], base[1] - 0.005, base[2] - 0.095), 0.014, 0.014), ((base[0], base[1] + 0.01, base[2] - 0.04), 0.024, 0.022)],
         SKIN, 3)


def arm(kind, side):
    """side -1 or 1; hangs from the shoulder"""
    w = LOOKS[kind]["width"]
    m = Mesh()
    x = side * 0.03
    loft(m, [((x * 1.6, -0.54, 0.0), 0.048 * w, 0.052), ((x * 1.3, -0.42, 0.0), 0.066 * w, 0.07), ((x, -0.29, 0.01), 0.058 * w, 0.064),
             ((x * 0.7, -0.24, 0.008), 0.064 * w, 0.07), ((x * 0.3, -0.08, 0.0), 0.078 * w, 0.085), ((-x * 0.5, 0.04, 0.0), 0.07 * w, 0.08)],
         ARM, 6)
    _hand(m, (x * 1.6, -0.54, 0.0), (0, -1, 0))
    return m


def aiming_arm(kind, side):
    """reaches forward from the shoulder to the middle, where both hands meet"""
    w = LOOKS[kind]["width"]
    m = Mesh()
    at = lambda f, y: (-side * 0.33 * f, y, -0.52 * f)
    loft(m, [(at(1.0, -0.12), 0.048 * w, 0.052), (at(0.74, -0.14), 0.066 * w, 0.07), (at(0.48, -0.15), 0.06 * w, 0.064),
             (at(0.16, -0.06), 0.078 * w, 0.084), (at(0.0, 0.0), 0.075 * w, 0.082)], ARM, 6)
    _hand(m, at(1.0, -0.12), (0, 0, -1))
    return m


def pistol():
    m = Mesh()
    loft(m, [((0, 0.0, -0.31), 0.028, 0.035), ((0, 0.0, 0.0), 0.034, 0.042)], METAL, 6)
    loft(m, [((0, -0.14, 0.03), 0.026, 0.035), ((0, -0.02, -0.005), 0.028, 0.04)], METAL, 6)
    return m


def reaching_arm(kind, side):
    """the creature's: out and drooping, fingers spread"""
    m = Mesh()
    at = lambda f, y: (side * 0.05 * f, y, -0.62 * f)
    loft(m, [(at(1.0, -0.12), 0.046, 0.05), (at(0.72, -0.1), 0.07, 0.072), (at(0.48, -0.14), 0.055, 0.058),
             (at(0.18, -0.07), 0.08, 0.086), (at(0.0, 0.0), 0.078, 0.084)], ARM, 6)
    _hand(m, at(1.0, -0.12), (0, 0, -1))
    for k in (-1, 0, 1):
        tip = at(1.0, -0.12)
        loft(m, [((tip[0] + k * 0.05, tip[1] - 0.07, tip[2] - 0.2), 0.006, 0.006),
                 ((tip[0] + k * 0.025, tip[1] - 0.02, tip[2] - 0.11), 0.016, 0.016)], SKIN, 3)
    return m


def parts(kind):
    """name in the hierarchy -> (model name, mesh, position under the root)"""
    arms = aiming_arm if kind == "officer" else reaching_arm if kind == "creature" else arm
    z = -0.11 if kind == "creature" else 0.0
    out = {"Body": (f"{kind}_body", body(kind), (0, 0, 0))}
    for label, side in (("L", -1), ("R", 1)):
        out[f"Leg{label}"] = (f"{kind}_leg{label}", leg(kind, side), (side * HIP[0], HIP[1], 0))
        out[f"Arm{label}"] = (f"{kind}_arm{label}", arms(kind, side), (side * SHOULDER[0] * LOOKS[kind]["width"], SHOULDER[1], z))
    if kind == "officer":
        out["Pistol"] = ("pistol", pistol(), (0, 1.36, -0.66))
    return out


def triangles(kind):
    return sum(len(points) - 2 for _, mesh, _ in parts(kind).values() for points, _ in mesh.faces)


def save(folder, kind):
    atlas(kind).save(folder / f"{kind}.png")
    for model, mesh, _ in parts(kind).values():
        mesh.save(folder / f"{model}.obj", smooth=model != "pistol")
