"""Original textures and low-poly models of the PS1 demo (used by build_demo.py)."""
import math
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

# the character and prop palette: one 8x8 swatch each, in a 64x64 atlas
PALETTE = {
    "skin": (232, 176, 128), "jacket": (46, 132, 84), "pants": (70, 62, 120), "boot": (74, 42, 30),
    "cap": (236, 196, 40), "hair": (100, 54, 28), "dark": (28, 26, 32), "white": (224, 224, 216),
    "red": (200, 40, 36), "blue": (36, 66, 190), "metal": (132, 136, 144), "glass": (80, 130, 170),
    "gold": (250, 206, 60), "gem": (190, 60, 220), "screen": (80, 220, 140), "navy": (30, 44, 84),
    "wood": (120, 78, 44), "leaf": (60, 110, 40), "tail": (255, 70, 40), "paper": (200, 190, 150),
    "stone": (120, 112, 104), "roof": (120, 50, 60), "tire": (20, 20, 22), "green": (40, 120, 70),
}
SWATCHES = list(PALETTE)


def _noisy(size, base, spread, seed):
    rnd = random.Random(seed)
    img = Image.new("RGB", size)
    px = img.load()
    for y in range(size[1]):
        for x in range(size[0]):
            v = rnd.randint(-spread, spread)
            px[x, y] = tuple(max(0, min(255, c + v)) for c in base)
    return img


def textures(folder: Path):
    folder.mkdir(parents=True, exist_ok=True)
    rnd = random.Random(7)

    atlas = Image.new("RGB", (64, 64))
    d = ImageDraw.Draw(atlas)
    for i, name in enumerate(SWATCHES):
        x, y = (i % 8) * 8, (i // 8) * 8
        d.rectangle([x, y, x + 7, y + 7], fill=PALETTE[name])
    atlas.save(folder / "palette.png")

    for name, base, spread in (("grass", (88, 118, 40), 26), ("sand", (206, 160, 78), 26),
                               ("rock", (104, 96, 84), 34), ("asphalt", (108, 108, 112), 14),
                               ("water", (50, 110, 170), 20), ("plaster", (150, 132, 100), 18)):
        img = _noisy((64, 64), base, spread, len(name) * 31)
        d = ImageDraw.Draw(img)
        if name == "grass":
            for _ in range(90):
                x, y = rnd.randrange(64), rnd.randrange(64)
                d.line([x, y, x + rnd.randint(-1, 1), y - 3], fill=(128, 156, 52))
        if name == "rock":
            for _ in range(14):
                x, y = rnd.randrange(64), rnd.randrange(64)
                d.arc([x - 9, y - 6, x + 9, y + 6], 20, 200, fill=(58, 52, 46))
        if name == "water":
            for y in range(4, 64, 11):
                d.arc([rnd.randrange(40), y, rnd.randrange(40) + 24, y + 6], 200, 340, fill=(150, 200, 230))
        img.save(folder / f"{name}.png")

    brick = Image.new("RGB", (64, 64), (176, 160, 134))
    d = ImageDraw.Draw(brick)
    for row in range(8):
        for col in range(-1, 5):
            x = col * 16 + (8 if row % 2 else 0)
            v = rnd.randint(-24, 24)
            d.rectangle([x + 1, row * 8 + 1, x + 15, row * 8 + 7], fill=(172 + v, 78 + v // 2, 46 + v // 3))
    brick.save(folder / "brick.png")

    stone = _noisy((64, 64), (150, 134, 108), 20, 3)
    d = ImageDraw.Draw(stone)
    for row in range(4):
        d.line([0, row * 16, 63, row * 16], fill=(70, 62, 52))
        for col in range(3):
            x = col * 24 + (12 if row % 2 else 0)
            d.line([x, row * 16, x, row * 16 + 15], fill=(70, 62, 52))
    stone.save(folder / "stone.png")

    planks = _noisy((64, 64), (140, 96, 52), 16, 4)
    d = ImageDraw.Draw(planks)
    for y in range(0, 64, 16):
        d.line([0, y, 63, y], fill=(60, 38, 20), width=2)
        for _ in range(6):
            x, yy = rnd.randrange(50), y + rnd.randrange(3, 14)
            d.line([x, yy, x + rnd.randint(6, 16), yy], fill=(100, 66, 34))
    planks.save(folder / "planks.png")

    crate = planks.copy()
    d = ImageDraw.Draw(crate)
    d.rectangle([0, 0, 63, 63], outline=(70, 42, 18), width=6)
    d.line([4, 4, 59, 59], fill=(90, 56, 26), width=7)
    for x, y in ((3, 3), (60, 3), (3, 60), (60, 60)):
        d.rectangle([x - 1, y - 1, x + 1, y + 1], fill=(200, 190, 160))
    crate.save(folder / "crate.png")

    stripes = Image.new("RGB", (64, 64))
    d = ImageDraw.Draw(stripes)
    for i in range(8):
        d.rectangle([i * 8, 0, i * 8 + 7, 63], fill=(126, 52, 150) if i % 2 else (216, 196, 226))
    for x in range(0, 64, 8):
        d.polygon([(x, 52), (x + 4, 63), (x + 8, 52)], fill=(240, 196, 50))
    stripes.save(folder / "tent.png")

    road = _noisy((64, 64), (104, 104, 110), 12, 9)
    d = ImageDraw.Draw(road)
    d.rectangle([30, 0, 33, 30], fill=(220, 220, 210))
    road.save(folder / "road.png")

    kerb = Image.new("RGB", (64, 64), (30, 26, 20))
    d = ImageDraw.Draw(kerb)
    for x in range(-64, 128, 32):
        d.polygon([(x, 0), (x + 16, 0), (x + 40, 32), (x + 16, 63), (x, 63), (x + 24, 32)], fill=(236, 196, 30))
    kerb.save(folder / "kerb.png")

    crowd = Image.new("RGB", (128, 64), (60, 50, 66))
    d = ImageDraw.Draw(crowd)
    for y in range(0, 64, 4):
        for x in range(0, 128, 3):
            d.rectangle([x, y, x + 1, y + 1], fill=(232, 180, 140))
            d.rectangle([x, y + 2, x + 1, y + 3], fill=tuple(rnd.choice((40, 90, 160, 220)) for _ in range(3)))
    crowd.save(folder / "crowd.png")

    banner = Image.new("RGB", (128, 32), (236, 232, 220))
    d = ImageDraw.Draw(banner)
    d.rectangle([0, 0, 127, 31], outline=(150, 30, 30), width=3)
    d.text((64, 16), "TURBO ENGI", fill=(30, 30, 80), anchor="mm", font=ImageFont.load_default(size=18))
    banner.save(folder / "banner.png")

    tiles = _noisy((64, 64), (96, 108, 108), 12, 11)
    d = ImageDraw.Draw(tiles)
    for v in (0, 32):
        d.line([v, 0, v, 63], fill=(40, 46, 48), width=2)
        d.line([0, v, 63, v], fill=(40, 46, 48), width=2)
    tiles.save(folder / "tiles.png")

    panel = Image.new("RGB", (64, 64), (60, 64, 66))
    d = ImageDraw.Draw(panel)
    d.rectangle([4, 6, 59, 36], fill=(12, 20, 16))
    for _ in range(28):
        x, y = rnd.randrange(8, 54), rnd.randrange(10, 32)
        d.line([x, y, x + rnd.randint(2, 10), y], fill=(210, 180, 50))
        d.line([x, y, x, y + rnd.randint(1, 5)], fill=(210, 180, 50))
    for y in range(42, 60, 6):
        for x in range(6, 58, 6):
            d.rectangle([x, y, x + 3, y + 3], fill=rnd.choice(((200, 50, 40), (60, 200, 90), (190, 190, 190))))
    panel.save(folder / "console.png")

    # cut-out textures (library:ps1 CUTOUT)
    flags = Image.new("RGBA", (128, 32), (0, 0, 0, 0))
    d = ImageDraw.Draw(flags)
    d.line([0, 2, 127, 2], fill=(60, 40, 30, 255), width=2)
    colours = ((220, 50, 50), (240, 200, 40), (50, 90, 210), (60, 170, 80))
    for i in range(8):
        d.polygon([(i * 16 + 1, 3), (i * 16 + 15, 3), (i * 16 + 8, 26)], fill=colours[i % 4] + (255,))
    flags.save(folder / "flags.png")

    tree = Image.new("RGBA", (64, 64), (0, 0, 0, 0))
    d = ImageDraw.Draw(tree)
    d.rectangle([29, 44, 35, 63], fill=(90, 58, 32, 255))
    for level, (top, half) in enumerate(((2, 14), (12, 20), (24, 26))):
        d.polygon([(32, top), (32 - half, top + 24), (32 + half, top + 24)], fill=(40 + level * 8, 92 + level * 6, 38, 255))
    for _ in range(260):
        x, y = rnd.randrange(64), rnd.randrange(46)
        if tree.getpixel((x, y))[3]:
            d.point((x, y), fill=(92, 140, 46, 255))
    tree.save(folder / "tree.png")

    hills = Image.new("RGBA", (256, 64), (0, 0, 0, 0))
    d = ImageDraw.Draw(hills)
    for layer, colour, base, amp in ((0, (150, 178, 170), 22, 14), (1, (86, 128, 84), 38, 12)):
        pts = [(x, base + int(amp * math.sin(x * math.tau * (2 + layer) / 256 + layer * 2))
                + rnd.randint(-2, 2)) for x in range(0, 257, 8)]
        d.polygon(pts + [(256, 64), (0, 64)], fill=colour + (255,))
    hills.save(folder / "hills.png")

    shadow = Image.new("RGBA", (32, 32), (0, 0, 0, 0))
    px = shadow.load()
    for y in range(32):
        for x in range(32):
            r = math.hypot(x - 15.5, y - 15.5) / 15.5
            a = max(0.0, 1.0 - r * r)
            px[x, y] = (150, 150, 150, int(255 * min(1.0, a * 1.4)))
    shadow.save(folder / "shadow.png")

    for name, inner, outer in (("fire", (255, 230, 140), (200, 50, 10)), ("flash", (255, 255, 220), (255, 150, 30))):
        img = Image.new("RGBA", (32, 32), (0, 0, 0, 0))
        px = img.load()
        for y in range(32):
            for x in range(32):
                r = math.hypot(x - 15.5, y - 15.5) / 15.5 + rnd.uniform(-0.22, 0.22)
                if r < 1.0:
                    px[x, y] = tuple(int(a + (b - a) * max(0.0, r)) for a, b in zip(inner, outer)) + (int(255 * min(1, 1.5 - r * 1.4)),)
        img.save(folder / f"{name}.png")


class Mesh:
    """A low-poly OBJ: quads and triangles with flat normals."""

    def __init__(self):
        self.faces = []

    def poly(self, points, uvs):
        self.faces.append((points, uvs))
        return self

    def quad(self, a, b, c, d, repeat=(1, 1), swatch=None):
        """a b c d counter-clockwise seen from the front, a bottom left"""
        if swatch:
            uvs = [swatch_uv(swatch)] * 4
        else:
            u, v = repeat
            uvs = [(0, 0), (u, 0), (u, v), (0, v)]
        return self.poly([a, b, c, d], uvs)

    def box(self, centre, size, swatch=None, repeat=(1, 1), top=1.0):
        """an axis box; top scales the upper face (a tapered limb, a car roof)"""
        cx, cy, cz = centre
        hx, hy, hz = (s / 2 for s in size)
        p = {}
        for ix in (-1, 1):
            for iy in (-1, 1):
                for iz in (-1, 1):
                    k = top if iy > 0 else 1.0
                    p[ix, iy, iz] = (cx + ix * hx * k, cy + iy * hy, cz + iz * hz * k)
        for face in (((-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1)),
                     ((1, -1, -1), (-1, -1, -1), (-1, 1, -1), (1, 1, -1)),
                     ((1, -1, 1), (1, -1, -1), (1, 1, -1), (1, 1, 1)),
                     ((-1, -1, -1), (-1, -1, 1), (-1, 1, 1), (-1, 1, -1)),
                     ((-1, 1, 1), (1, 1, 1), (1, 1, -1), (-1, 1, -1)),
                     ((-1, -1, -1), (1, -1, -1), (1, -1, 1), (-1, -1, 1))):
            self.quad(*(p[k] for k in face), repeat=repeat, swatch=swatch)
        return self

    def cone(self, centre, radius, height, sides, top_radius=0.0, swatch=None, repeat=1):
        cx, cy, cz = centre
        for i in range(sides):
            a0, a1 = math.tau * i / sides, math.tau * (i + 1) / sides

            def ring(a, r, y):
                return (cx + math.sin(a) * r, cy + y, cz + math.cos(a) * r)

            u0, u1 = repeat * i / sides, repeat * (i + 1) / sides
            pts = [ring(a0, radius, 0), ring(a1, radius, 0), ring(a1, top_radius, height)]
            uvs = [(u0, 0), (u1, 0), (u1, 1)]
            if top_radius > 0:
                pts.append(ring(a0, top_radius, height))
                uvs.append((u0, 1))
            if swatch:
                uvs = [swatch_uv(swatch)] * len(pts)
            self.poly(pts, uvs)
        return self

    def grid(self, x0, z0, x1, z1, step, height=lambda x, z: 0.0, per_tile=1.0):
        """an up-facing floor cut into small cells: large polygons warp too much"""
        nx, nz = max(1, round((x1 - x0) / step)), max(1, round((z1 - z0) / step))
        for i in range(nx):
            for j in range(nz):
                xa, xb = x0 + (x1 - x0) * i / nx, x0 + (x1 - x0) * (i + 1) / nx
                za, zb = z0 + (z1 - z0) * j / nz, z0 + (z1 - z0) * (j + 1) / nz
                pts = [(xa, height(xa, zb), zb), (xb, height(xb, zb), zb), (xb, height(xb, za), za), (xa, height(xa, za), za)]
                self.poly(pts, [(p[0] / per_tile, -p[2] / per_tile) for p in pts])
        return self

    def save(self, path: Path, smooth=False):
        """smooth shares each corner's normal between its faces (Gouraud shading over a rounded limb)"""
        def key(p):
            return tuple(round(x, 4) for x in p)

        shared = {}
        if smooth:
            for points, _ in self.faces:
                a, b, c = points[0], points[1], points[2]
                e1, e2 = [b[i] - a[i] for i in range(3)], [c[i] - a[i] for i in range(3)]
                face = (e1[1] * e2[2] - e1[2] * e2[1], e1[2] * e2[0] - e1[0] * e2[2], e1[0] * e2[1] - e1[1] * e2[0])
                for p in points:
                    total = shared.setdefault(key(p), [0.0, 0.0, 0.0])
                    for i in range(3):
                        total[i] += face[i]
        v, t, n, f = [], [], [], []
        for points, uvs in self.faces:
            a, b, c = points[0], points[1], points[2]
            e1, e2 = [b[i] - a[i] for i in range(3)], [c[i] - a[i] for i in range(3)]
            nx = (e1[1] * e2[2] - e1[2] * e2[1], e1[2] * e2[0] - e1[0] * e2[2], e1[0] * e2[1] - e1[1] * e2[0])
            length = math.sqrt(sum(x * x for x in nx)) or 1.0
            n.append("vn %.4f %.4f %.4f" % tuple(x / length for x in nx))
            idx = []
            for p, uv in zip(points, uvs):
                v.append("v %.4f %.4f %.4f" % p)
                t.append("vt %.5f %.5f" % uv)
                if smooth:
                    total = shared[key(p)]
                    size = math.sqrt(sum(x * x for x in total)) or 1.0
                    n.append("vn %.4f %.4f %.4f" % tuple(x / size for x in total))
                idx.append(f"{len(v)}/{len(t)}/{len(n)}")
            f.append("f " + " ".join(idx))
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("\n".join(v + t + n + f) + "\n")


def swatch_uv(name):
    i = SWATCHES.index(name)
    return ((i % 8) * 8 + 4) / 64.0, 1.0 - ((i // 8) * 8 + 4) / 64.0
