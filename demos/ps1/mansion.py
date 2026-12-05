"""An original manor and garden for the PS1 demo's character gallery: about 2000 triangles."""
import math
import random

from PIL import Image, ImageDraw

from art import Mesh


def _speckle(size, base, spread, seed):
    rnd = random.Random(seed)
    img = Image.new("RGB", size)
    img.putdata([tuple(max(0, min(255, c + v)) for c in base)
                 for v in (rnd.randint(-spread, spread) for _ in range(size[0] * size[1]))])
    return img


def textures(folder):
    rnd = random.Random(21)

    def stones(name, base, mortar, rows, per_row, seed, moss=0):
        img = _speckle((128, 128), mortar, 8, seed)
        d = ImageDraw.Draw(img)
        h = 128 // rows
        for row in range(rows):
            x = -rnd.randint(0, 20)
            while x < 128:
                w = rnd.randint(128 // per_row - 6, 128 // per_row + 8)
                k = rnd.uniform(0.75, 1.15)
                tone = tuple(min(255, int(c * k)) for c in base)
                d.rectangle([x + 1, row * h + 1, x + w - 1, (row + 1) * h - 1], fill=tone)
                d.line([x + 1, row * h + 1, x + w - 1, row * h + 1], fill=tuple(min(255, c + 30) for c in tone))
                d.line([x + 1, (row + 1) * h - 1, x + w - 1, (row + 1) * h - 1], fill=tuple(c // 2 for c in tone))
                x += w
        for _ in range(900):
            img.putpixel((rnd.randrange(128), rnd.randrange(128)), tuple(max(0, c + rnd.randint(-34, 20)) for c in base))
        for _ in range(moss):
            x, y = rnd.randrange(128), 127 - int(rnd.random() ** 3 * 60)
            d.ellipse([x, y, x + rnd.randint(1, 5), y + rnd.randint(1, 4)], fill=(rnd.randint(60, 84), rnd.randint(88, 112), 48))
        img.quantize(64).save(folder / f"{name}.png")

    stones("manor_wall", (150, 142, 124), (78, 74, 66), 10, 6, 1, moss=140)
    stones("shingles", (96, 100, 116), (40, 40, 52), 12, 10, 2, moss=30)
    stones("cobble", (122, 116, 108), (66, 62, 56), 8, 8, 3, moss=60)

    door = _speckle((64, 128), (132, 80, 40), 9, 4)
    d = ImageDraw.Draw(door)
    for x in range(0, 64, 11):
        d.line([x, 0, x, 127], fill=(88, 50, 24))
    for y in (8, 50, 90):
        for x in (7, 35):
            d.rectangle([x, y, x + 22, y + 30], outline=(70, 38, 18), width=2)
            d.line([x + 2, y + 2, x + 20, y + 2], fill=(180, 122, 70))
    d.ellipse([49, 66, 55, 72], fill=(222, 188, 92))
    door.quantize(64).save(folder / "door.png")

    window = Image.new("RGB", (64, 96), (66, 48, 34))
    d = ImageDraw.Draw(window)
    for y in range(7, 90):
        k = 1.0 - abs(y - 40) / 90
        d.line([7, y, 56, y], fill=(int(250 * k), int(196 * k), int(96 * k)))
    d.polygon([(7, 7), (22, 7), (10, 88), (7, 88)], fill=(120, 40, 40))
    d.polygon([(56, 7), (41, 7), (53, 88), (56, 88)], fill=(120, 40, 40))
    for x in (30, 31, 32):
        d.line([x, 6, x, 90], fill=(66, 48, 34))
    for y in (34, 35, 62, 63):
        d.line([6, y, 57, y], fill=(66, 48, 34))
    window.save(folder / "window.png")

    sky = Image.new("RGB", (256, 128))
    d = ImageDraw.Draw(sky)
    for y in range(128):
        k = y / 127
        d.line([0, y, 255, y], fill=(int(18 + 120 * k), int(30 + 118 * k), int(82 + 100 * k)))
    for _ in range(260):
        x, y = rnd.randrange(256), rnd.randrange(14, 100)
        rx, ry = rnd.randint(3, 17), rnd.randint(2, 6)
        tone = int(110 + 100 * (y / 100) + rnd.randint(-20, 20))
        for dx in (-256, 0, 256):
            d.ellipse([x - rx + dx, y - ry, x + rx + dx, y + ry], fill=(tone, tone - 6, min(255, tone + 14)))
    sky.quantize(64, dither=Image.FLOYDSTEINBERG).convert("RGB").save(folder / "sky.png")

    def sprite(name, size, leaves, blobs, trunk, colour):
        img = Image.new("RGBA", size, (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        w, h = size
        if trunk:
            d.rectangle([w // 2 - 3, h - trunk, w // 2 + 3, h - 1], fill=(88, 58, 36, 255))
        for _ in range(blobs):
            x, y = leaves(rnd)
            k = 1.25 - 0.7 * (y / h) + rnd.uniform(-0.18, 0.18)
            d.ellipse([x - 3, y - 2, x + 3, y + 2], fill=tuple(min(255, int(c * k)) for c in colour) + (255,))
        img.save(folder / f"{name}.png")

    def pine(r):
        y = r.randint(6, 104)
        half = 5 + (y % 26) * 0.7 + y * 0.18
        return 32 + r.uniform(-half, half), y

    def oval(cx, cy, rx, ry):
        def at(r):
            a, k = r.random() * math.tau, math.sqrt(r.random())
            return cx + math.cos(a) * rx * k, cy + math.sin(a) * ry * k
        return at

    sprite("pine", (64, 128), pine, 520, 26, (44, 96, 56))
    sprite("oak", (96, 128), oval(48, 48, 42, 44), 620, 48, (84, 130, 44))
    sprite("bush", (64, 48), oval(32, 28, 28, 18), 300, 0, (92, 136, 50))


def models(folder):
    def save(name, mesh):
        mesh.save(folder / f"{name}.obj")

    def wall(mesh, x0, z0, x1, z1, y0, y1, step=2.0):
        """a wall seen from the left of x0->x1, cut small so affine warping stays mild"""
        length = math.hypot(x1 - x0, z1 - z0)
        nx, ny = max(1, round(length / step)), max(1, round((y1 - y0) / step))
        for i in range(nx):
            for j in range(ny):
                a = (x0 + (x1 - x0) * i / nx, z0 + (z1 - z0) * i / nx)
                b = (x0 + (x1 - x0) * (i + 1) / nx, z0 + (z1 - z0) * (i + 1) / nx)
                lo, hi = y0 + (y1 - y0) * j / ny, y0 + (y1 - y0) * (j + 1) / ny
                u0, u1 = length * i / nx / 3, length * (i + 1) / nx / 3
                mesh.poly([(a[0], lo, a[1]), (b[0], lo, b[1]), (b[0], hi, b[1]), (a[0], hi, a[1])],
                          [(u0, lo / 3), (u1, lo / 3), (u1, hi / 3), (u0, hi / 3)])

    walls, roof, trim = Mesh(), Mesh(), Mesh()
    for x0, x1, front, height in ((-5, 5, -8.0, 5.0), (-9, -5, -7.0, 4.0), (5, 9, -7.0, 4.0)):
        back = -13.0
        wall(walls, x0, front, x1, front, 0, height)
        wall(walls, x1, front, x1, back, 0, height)
        wall(walls, x1, back, x0, back, 0, height)
        wall(walls, x0, back, x0, front, 0, height)
        mid, rise = (front + back) / 2, 2.6 if height > 4 else 1.8
        for k in range(int(x1 - x0) // 2):
            a, b = x0 + k * 2, x0 + k * 2 + 2
            roof.poly([(a, height, front + 0.4), (b, height, front + 0.4), (b, height + rise, mid), (a, height + rise, mid)],
                      [(k, 0), (k + 1, 0), (k + 1, 1.5), (k, 1.5)])
            roof.poly([(b, height, back - 0.4), (a, height, back - 0.4), (a, height + rise, mid), (b, height + rise, mid)],
                      [(k, 0), (k + 1, 0), (k + 1, 1.5), (k, 1.5)])
        walls.poly([(x0, height, back), (x0, height, front), (x0, height + rise, mid)], [(0, 0), (1.6, 0), (0.8, 0.8)])
        walls.poly([(x1, height, front), (x1, height, back), (x1, height + rise, mid)], [(0, 0), (1.6, 0), (0.8, 0.8)])
        trim.box(((x0 + x1) / 2, height - 0.08, front + 0.06), (x1 - x0 + 0.2, 0.18, 0.16), "wood")
        trim.box(((x0 + x1) / 2, 0.2, front + 0.08), (x1 - x0 + 0.2, 0.4, 0.2), "stone")
    for x in (-3.4, 3.2):  # chimneys
        trim.box((x, 7.4, -11.2), (0.8, 2.2, 0.8), "stone").box((x, 8.6, -11.2), (1.0, 0.22, 1.0), "dark")
    for x in (-1.3, 1.3):  # porch
        trim.box((x, 1.45, -6.9), (0.24, 2.9, 0.24), "paper").box((x, 0.12, -6.9), (0.4, 0.24, 0.4), "stone")
    trim.box((0, 2.98, -7.4), (3.2, 0.18, 1.5), "wood")
    for i in range(3):
        trim.box((0, 0.27 - i * 0.1, -7.6 + i * 0.4), (2.8, 0.1 + 0.0 * i, 0.4), "stone")
    roof.poly([(-1.7, 3.07, -6.6), (1.7, 3.07, -6.6), (0, 4.1, -6.6)], [(0, 0), (2, 0), (1, 0.8)])
    save("manor_walls", walls)
    save("manor_roof", roof)
    save("manor_trim", trim)

    save("door", Mesh().quad((-0.75, 0, 0), (0.75, 0, 0), (0.75, 2.6, 0), (-0.75, 2.6, 0)))
    windows = Mesh()
    for x, y, z in ((-3.4, 0.9, -7.98), (3.4, 0.9, -7.98), (-3.4, 3.1, -7.98), (0, 3.3, -7.98), (3.4, 3.1, -7.98),
                    (-7, 1.2, -6.98), (7, 1.2, -6.98)):
        windows.quad((x - 0.55, y, z), (x + 0.55, y, z), (x + 0.55, y + 1.45, z), (x - 0.55, y + 1.45, z))
    save("windows", windows)

    save("lawn", Mesh().grid(-18, -18, -2, 12, 2.0, per_tile=3.0).grid(2, -18, 18, 12, 2.0, per_tile=3.0))
    save("walk", Mesh().grid(-2, -8, 2, 12, 1.0, per_tile=2.0))
    fence = Mesh()
    posts = [(x * 0.7, 11.0) for x in range(-20, 21) if abs(x) > 3] + [(s * 14.0, 11.0 - i * 0.7) for s in (-1, 1) for i in range(1, 22)]
    for x, z in posts:
        fence.box((x, 0.55, z), (0.08, 1.1, 0.08), "tire")
    for s in (-1, 1):
        fence.box((s * 8.4, 0.9, 11.0), (11.4, 0.08, 0.06), "tire").box((s * 14.0, 0.9, 3.6), (0.06, 0.08, 14.8), "tire")
        fence.box((s * 2.4, 1.0, 11.0), (0.5, 2.0, 0.5), "stone").box((s * 2.4, 2.15, 11.0), (0.65, 0.3, 0.65), "dark")
    save("fence", fence)
    lamp = Mesh().cone((0, 0, 0), 0.14, 0.4, 6, top_radius=0.08, swatch="dark").box((0, 1.6, 0), (0.1, 2.6, 0.1), "dark")
    lamp.box((0, 3.05, 0), (0.34, 0.4, 0.34), "gold", top=1.25).cone((0, 3.25, 0), 0.34, 0.28, 4, swatch="dark")
    save("lamp", lamp)
    for name, w, h in (("pine", 3.0, 6.0), ("oak", 3.8, 5.0), ("bush", 1.4, 1.05)):
        mesh = Mesh()
        for dx, dz in ((w / 2, 0), (0, w / 2), (-w / 2, 0), (0, -w / 2)):
            mesh.quad((-dx, 0, -dz), (dx, 0, dz), (dx, h, dz), (-dx, h, -dz))
        save(name, mesh)
    dome = Mesh()
    for i in range(20):
        a0, a1 = math.tau * i / 20, math.tau * (i + 1) / 20
        rows = ((70, -4), (66, 18), (46, 40), (8, 52))
        for j, ((r0, y0), (r1, y1)) in enumerate(zip(rows, rows[1:])):
            p = lambda a, r, y: (math.sin(a) * r, y, math.cos(a) * r)
            u0, u1 = i / 10, (i + 1) / 10
            dome.poly([p(a1, r0, y0), p(a0, r0, y0), p(a0, r1, y1), p(a1, r1, y1)],
                      [(u1, j / 3), (u0, j / 3), (u0, (j + 1) / 3), (u1, (j + 1) / 3)])
    save("sky_dome", dome)
