"""Builds the PS1 demo project (three levels and a character gallery) with the editor's own MCP tools.

    JASPER_EDITOR=<jasperengine-editor> python3 demos/ps1/build_demo.py <empty output folder>
"""
import asyncio
import math
import random
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "tools" / "mcp"))
import characters  # noqa: E402
import mansion  # noqa: E402
from art import Mesh, textures  # noqa: E402
from harness import Editor  # noqa: E402

M = "submeshes[0].material."
UP = {"euler": [0, 0, 0]}


def models(folder: Path):
    def save(name, mesh):
        mesh.save(folder / f"{name}.obj")

    for kind in characters.LOOKS:
        characters.save(folder, kind)

    # props
    save("crate", Mesh().box((0, 0.5, 0), (1, 1, 1)))
    save("gem", Mesh().cone((0, 0.35, 0), 0.24, 0.34, 6, swatch="gem").cone((0, 0.35, 0), 0.24, -0.34, 6, swatch="gem"))
    save("tent_wall", Mesh().cone((0, 0, 0), 2.2, 2.2, 8, top_radius=1.9, repeat=4))
    save("tent_roof", Mesh().cone((0, 2.2, 0), 2.5, 1.8, 8, repeat=4))
    tent_trim = Mesh().box((0, 4.2, 0), (0.1, 0.5, 0.1), "wood").box((0.3, 4.3, 0), (0.5, 0.25, 0.04), "red")
    save("tent_trim", tent_trim.quad((-0.6, 0, 2.18), (0.6, 0, 2.18), (0.35, 1.6, 2.1), (-0.35, 1.6, 2.1), swatch="dark"))
    wall = Mesh()
    for i in range(-12, 12, 2):
        wall.box((i + 1, 1.5, 0), (2, 3, 1), repeat=(1, 1.5))
        wall.box((i + 0.5, 3.3, 0), (0.8, 0.6, 1), repeat=(0.4, 0.3))
    save("wall", wall)
    tower = Mesh().cone((0, 0, 0), 1.6, 5, 8, top_radius=1.5, repeat=4)
    save("tower", tower)
    save("tower_roof", Mesh().cone((0, 5, 0), 1.9, 2.2, 8, swatch="roof"))
    save("log", Mesh().box((0, 0.2, 0), (6, 0.4, 0.9), repeat=(3, 0.5)))
    rocks = Mesh()
    rnd = random.Random(5)
    for side in (-1, 1):
        for i in range(18):
            z = 6 - i * 2.0
            rocks.box((side * (8.6 + rnd.random()), 0.5, z), (1.8, 1.0 + rnd.random(), 2.2), repeat=(1, 1), top=0.55)
    save("rocks", rocks)
    cross = Mesh().quad((-1.2, 0, 0), (1.2, 0, 0), (1.2, 3, 0), (-1.2, 3, 0)).quad((0, 0, 1.2), (0, 0, -1.2), (0, 3, -1.2), (0, 3, 1.2))
    cross.quad((1.2, 0, 0), (-1.2, 0, 0), (-1.2, 3, 0), (1.2, 3, 0)).quad((0, 0, -1.2), (0, 0, 1.2), (0, 3, 1.2), (0, 3, -1.2))
    save("tree", cross)
    save("flags", Mesh().quad((-5, 0, 0), (5, 0, 0), (5, 0.9, 0), (-5, 0.9, 0), repeat=(2, 1))
         .quad((5, 0, 0), (-5, 0, 0), (-5, 0.9, 0), (5, 0.9, 0), repeat=(2, 1)))
    save("pole", Mesh().box((0, 1.7, 0), (0.15, 3.4, 0.15), "wood"))

    def hill(x, z):
        return max(0.0, abs(x) - 9.5) * 0.45 * (1 + 0.3 * math.sin(z * 0.4))

    save("meadow", Mesh().grid(-26, -34, -3, 10, 1.6, hill, 2.0).grid(3, -34, 26, 10, 1.6, hill, 2.0))
    save("path", Mesh().grid(-3, -15, 3, 10, 1.2, per_tile=2.4).grid(-3, -34, 3, -19, 1.2, per_tile=2.4))
    save("river_bed", Mesh().grid(-3, -19, 3, -15, 1.2, lambda x, z: -0.12, 2.0))
    save("water", Mesh().grid(-3, -19, 3, -15, 1.0, lambda x, z: -0.01, 2.0))

    def ring(name, radius, rows, y0, y1):
        mesh = Mesh()
        for i in range(24):
            a0, a1 = math.tau * i / 24, math.tau * (i + 1) / 24
            p = lambda a, y: (math.sin(a) * radius, y, math.cos(a) * radius)
            mesh.poly([p(a1, y0), p(a0, y0), p(a0, y1), p(a1, y1)],
                      [(i / 24 * rows + rows / 24, 0), (i / 24 * rows, 0), (i / 24 * rows, 1), (i / 24 * rows + rows / 24, 1)])
        save(name, mesh)

    ring("horizon", 55, 4, -3, 14)
    ring("horizon_far", 75, 4, -3, 18)

    # the race
    rx, rz = 34.0, 22.0

    def at(a, lane, y=0.0):
        return ((rx + lane) * math.cos(a), y, -(rz + lane) * math.sin(a))

    road, ground, rail, stands, wall_ = Mesh(), Mesh(), Mesh(), Mesh(), Mesh()
    for i in range(96):
        a, b = math.tau * i / 96, math.tau * (i + 1) / 96
        for lane in range(4):
            l0, l1 = -5 + lane * 2.5, -2.5 + lane * 2.5
            road.poly([at(a, l0), at(a, l1), at(b, l1), at(b, l0)],
                      [(lane / 4, 0), ((lane + 1) / 4, 0), ((lane + 1) / 4, 1), (lane / 4, 1)])
        for l0, l1 in ((-15, -10), (-10, -5), (5, 10), (10, 15)):
            ground.poly([at(a, l0, -0.02), at(a, l1, -0.02), at(b, l1, -0.02), at(b, l0, -0.02)], [(0, 0), (2, 0), (2, 1), (0, 1)])
        rail.quad(at(a, 5.4), at(b, 5.4), at(b, 5.4, 0.9), at(a, 5.4, 0.9))
        rail.quad(at(b, -5.4), at(a, -5.4), at(a, -5.4, 0.9), at(b, -5.4, 0.9))
        if 8 < i < 56:
            wall_.quad(at(a, 7.5), at(b, 7.5), at(b, 7.5, 1.6), at(a, 7.5, 1.6))
            stands.quad(at(a, 7.5, 1.6), at(b, 7.5, 1.6), at(b, 12.5, 5.5), at(a, 12.5, 5.5), repeat=(0.5, 2))
    for mesh in (rail, wall_, stands):  # seen from both sides
        mesh.faces += [(points[::-1], uvs[::-1]) for points, uvs in mesh.faces]
    save("road", road)
    save("verge", ground)
    save("rail", rail)
    save("stands", stands)
    save("stand_wall", wall_)
    save("infield", Mesh().grid(-24, -12, 24, 12, 3.0, lambda x, z: -0.03, 3.0))
    save("banner", Mesh().quad((-3, 0, 0), (3, 0, 0), (3, 1.5, 0), (-3, 1.5, 0)).quad((3, 0, 0), (-3, 0, 0), (-3, 1.5, 0), (3, 1.5, 0)))
    for name, paint in (("car_blue", "blue"), ("car_red", "red"), ("car_green", "green")):
        car = Mesh().box((0, 0.45, 0), (1.6, 0.4, 3.2), paint, top=0.94).box((0, 0.84, 0.25), (1.4, 0.42, 1.6), "glass", top=0.68)
        car.box((0, 1.07, 0.25), (0.98, 0.07, 1.1), paint).box((0, 0.67, -1.05), (0.4, 0.03, 1.0), "white")
        car.box((0, 0.67, 1.35), (0.4, 0.03, 0.5), "white").box((0, 0.82, 1.55), (1.5, 0.08, 0.24), paint)
        for sx in (-1, 1):
            car.box((sx * 0.5, 0.5, 1.61), (0.4, 0.15, 0.03), "tail").box((sx * 0.5, 0.48, -1.6), (0.35, 0.14, 0.03), "gold")
            for sz in (-1.05, 1.05):
                car.box((sx * 0.82, 0.3, sz), (0.28, 0.6, 0.6), "tire").box((sx * 0.97, 0.3, sz), (0.02, 0.28, 0.28), "metal")
        save(name, car)

    # the basement
    save("floor_tiles", Mesh().grid(-5, -9, 5, 5, 1.0, per_tile=2.0))
    walls = Mesh()
    for i in range(-5, 5):
        for y in (0, 1.5, 3.0):
            walls.quad((i, y, -9), (i + 1, y, -9), (i + 1, y + 1.5, -9), (i, y + 1.5, -9), repeat=(0.5, 0.75))
            walls.quad((i + 1, y, 5), (i, y, 5), (i, y + 1.5, 5), (i + 1, y + 1.5, 5), repeat=(0.5, 0.75))
    for j in range(-9, 5):
        for y in (0, 1.5, 3.0):
            walls.quad((-5, y, j + 1), (-5, y, j), (-5, y + 1.5, j), (-5, y + 1.5, j + 1), repeat=(0.5, 0.75))
            walls.quad((5, y, j), (5, y, j + 1), (5, y + 1.5, j + 1), (5, y + 1.5, j), repeat=(0.5, 0.75))
    save("walls", walls)
    desk = Mesh().box((0, 0.82, 0), (2.0, 0.12, 1.0), repeat=(2, 1))
    for sx in (-0.9, 0.9):
        desk.box((sx, 0.38, 0), (0.14, 0.76, 0.9), repeat=(0.3, 1))
    save("desk", desk)
    clutter = Mesh().box((-0.55, 1.15, -0.1), (0.55, 0.52, 0.5), "paper").box((-0.55, 1.17, 0.16), (0.4, 0.34, 0.02), "screen")
    clutter.box((0.1, 0.91, 0.2), (0.6, 0.06, 0.24), "metal").box((0.65, 0.93, -0.1), (0.34, 0.1, 0.44), "white")
    clutter.box((0.55, 1.0, -0.12), (0.3, 0.04, 0.4), "red").box((0.8, 0.98, 0.3), (0.1, 0.2, 0.1), "white")
    clutter.box((-0.1, 0.9, -0.3), (0.34, 0.03, 0.26), "blue")
    save("clutter", clutter)
    save("chair", Mesh().box((0, 0.5, 0), (0.6, 0.1, 0.6), "dark").box((0, 0.95, 0.27), (0.56, 0.7, 0.1), "metal").box((0, 0.25, 0), (0.08, 0.5, 0.08), "metal"))
    save("console", Mesh().quad((-1.8, 0, 0), (1.8, 0, 0), (1.8, 2.0, 0), (-1.8, 2.0, 0), repeat=(2, 1)))
    save("cabinet", Mesh().box((0, 0.55, 0), (3.6, 1.1, 0.8), "metal").box((-1.2, 1.2, 0), (0.5, 0.18, 0.4), "dark").box((0.4, 1.2, 0), (0.9, 0.12, 0.4), "navy"))
    save("barrel", Mesh().cone((0, 0, 0), 0.42, 1.1, 8, top_radius=0.42, swatch="red").cone((0, 1.1, 0), 0.42, 0.01, 8, swatch="dark"))

    # effects: flat shadow, crossed flames
    save("shadow", Mesh().quad((-0.7, 0, 0.7), (0.7, 0, 0.7), (0.7, 0, -0.7), (-0.7, 0, -0.7)))
    fire = Mesh()
    for dx, dz in ((0.45, 0), (0, 0.45), (-0.45, 0), (0, -0.45), (0.32, 0.32), (-0.32, -0.32), (0.32, -0.32), (-0.32, 0.32)):
        fire.quad((-dx, 0, -dz), (dx, 0, dz), (dx, 0.95, dz), (-dx, 0.95, -dz))
    save("fire", fire)


class Level:
    def __init__(self, ed, scene):
        self.ed, self.scene = ed, scene
        self.texts = []

    async def make(self, name, kind="empty", pos=(0, 0, 0), values=None, parent=None, **extra):
        args = dict(scene=self.scene, name=name, type=kind, **extra)
        if kind not in ("fog", "text"):
            args["position"] = list(pos)
        if parent is not None:
            args["parent"] = parent
        result = await self.ed.call("create_entity", **args)
        eid = (result.get("entity") or result["entities"][0])["id"]
        if values:
            await self.ed.call("set_properties", scene=self.scene, entity=eid, values=values)
        return eid

    async def mesh(self, name, model, texture="palette", pos=(0, 0, 0), features=(), parent=None,
                   lit=True, rot=None, scale=None, params=None):
        extra = {"model": f"assets/ps1/{model}.obj"}
        if rot is not None:
            extra["rotation"] = {"euler": [0, rot, 0]}
        if scale is not None:
            extra["scale"] = list(scale)
        values = {M + "shader": "library:ps1", M + "shaderTextures": {"u_baseTexture": f"assets/ps1/{texture}.png"}}
        # the console's 15-bit textures: 32 levels a channel
        params = {"textureLevels": 32, **(params or {})}
        if features:
            values[M + "shaderFeatures"] = {f: True for f in features}
        if params:
            values[M + "shaderParams"] = params
        if not lit or any(f.startswith("SEMI") for f in features):
            values["receiveLights"] = False
            values["castShadows"] = False
        eid = await self.make(name, "model", pos, None, parent, **extra)
        await self.ed.call("set_properties", scene=self.scene, entity=eid, values={"mesh": values})
        return eid

    async def person(self, kind, pos, name="Hero", rot=None):
        extra = {} if rot is None else {"rotation": {"euler": [0, rot, 0]}}
        root = await self.make(name, pos=pos, **extra)
        for part, (model, _, offset) in characters.parts(kind).items():
            texture = kind
            await self.mesh(part, model, texture, offset, parent=root)

    async def shadow(self, name, pos, scale=(1, 1, 1)):
        await self.mesh(name, "shadow", "shadow", pos, ("SEMI_SUBTRACT",), scale=scale)

    def text(self, name, text, anchor, pos, size, colour):
        self.texts.append((name, text, anchor, pos, size, colour))

    # UI widgets in a 3D scene sit in its world, so the HUD is a UI scene attached to the level
    async def hud(self, name):
        made = await self.ed.call("create_scene", name=name, type="UI")
        hud = made["scene"]["id"]
        await self.ed.call("set_scene_settings", scene=hud, settings={"canvas_scaler": {
            "use_project_default": False, "mode": "scale_with_screen_size", "reference": [960, 720], "match": 1.0}})
        for entity, text, anchor, pos, size, colour in self.texts:
            result = await self.ed.call("create_entity", scene=hud, name=entity, type="text")
            eid = (result.get("entity") or result["entities"][0])["id"]
            await self.ed.call("set_properties", scene=hud, entity=eid, values={"ui": {"color": colour}, "text": {
                "text": text, "font": "builtin:pixel", "fontSize": size,
                "shadowEnabled": True, "shadowColor": [0, 0, 0, 1], "shadowOffset": [2, 2]}})
            await self.ed.call("set_rect_layout", scene=hud, items=[{"entity": eid, "anchor": anchor, "position": list(pos)}])
        await self.ed.call("save_scene", scene=hud, path=f"{name}.scene")
        await self.ed.call("edit_build_scenes", action="add", scene=f"{name}.scene")
        await self.ed.call("set_child_scene", scene=self.scene, child=hud, start_active=True, loaded_inline=True)


async def level(ed, name, script, sky, ambient, sun, fog, screen):
    made = await ed.call("create_scene", name=name, type="3D", close_previous=True, unsaved="discard")
    lv = Level(ed, made["scene"]["id"])
    await ed.call("set_scene_settings", scene=lv.scene, settings={
        "background_color": sky + [1.0], "global_illumination_color": [1, 1, 1], "global_illumination_intensity": ambient,
        "post_process": [{"shader": "library:ps1_screen", "uniforms": screen}],
        "canvas_scaler": {"use_project_default": False, "mode": "scale_with_screen_size", "reference": [960, 720], "match": 1.0}})
    names = {}
    for wanted in ("Sun", "Sky", "Skybox", "Main Camera"):
        for e in (await ed.call("find_entities", scene=lv.scene, name=wanted))["entities"]:
            names[e.get("name", wanted)] = e["id"]
    for n, eid in names.items():
        if "sky" in n.lower():
            await ed.call("delete_entities", scene=lv.scene, entities=[eid])
        elif "sun" in n.lower():
            await ed.call("set_properties", scene=lv.scene, entity=eid, values={
                "light": {"intensity": sun, "color": [1.0, 0.94, 0.82]}})
    await lv.make("Fog", "fog", values={"fog": {"type": "linear", "color": fog[0], "linearStart": fog[1], "linearEnd": fog[2]}})
    camera = next((i for n, i in names.items() if n == "Main Camera"), None)
    if camera is None:
        camera = await lv.make("Main Camera", "camera")
    await ed.call("set_main_camera", scene=lv.scene, entity=camera)
    await ed.call("set_properties", scene=lv.scene, entity=camera, values={"camera": {"useTarget": True, "yfov": 0.9, "far": 220.0}})
    await ed.call("create_script", scene=lv.scene, entity=camera, kind="lua", name=script,
                  content=(HERE / "lua" / f"{script}.lua").read_text(), overwrite=True)
    return lv, camera


async def save(ed, lv, name, index):
    await ed.call("save_scene", scene=lv.scene, path=f"{name}.scene")
    await ed.call("edit_build_scenes", action="add", scene=f"{name}.scene")
    if index == 0:
        await ed.call("edit_build_scenes", action="set_start", scene=f"{name}.scene")
    await lv.hud(f"Hud{name}")
    await ed.call("save_scene", scene=lv.scene)


async def village(ed):
    lv, camera = await level(ed, "Aldea", "AldeaGame", [0.55, 0.66, 0.86], 0.75, 0.9,
                             ([0.60, 0.68, 0.80], 22.0, 80.0), {"barsY": [0.05, 0, 0, 0]})
    await lv.mesh("Horizon", "horizon", "hills", features=("CUTOUT",), lit=False)
    await lv.mesh("Meadow", "meadow", "grass")
    await lv.mesh("Path", "path", "sand")
    await lv.mesh("RiverBed", "river_bed", "rock")
    await lv.mesh("Water", "water", "water", features=("SEMI_AVERAGE",))
    await lv.mesh("Rocks", "rocks", "rock")
    await lv.mesh("Log", "log", "planks", (-2.6, 0, 4.6), rot=12)
    for i, (x, y, z) in enumerate(((2.2, 0, -8), (3.3, 0, -8.3), (2.7, 1, -8.1), (-4.5, 0, -12), (-2, 0, -17), (4.5, 0, -22))):
        await lv.mesh(f"Crate{i}", "crate", "crate", (x, y, z), rot=i * 17)
    for i, (x, z) in enumerate(((5.6, -14), (-6.2, -24))):
        await lv.mesh(f"TentWall{i}", "tent_wall", "tent", (x, 0, z))
        await lv.mesh(f"TentRoof{i}", "tent_roof", "tent", (x, 0, z))
        await lv.mesh(f"TentTrim{i}", "tent_trim", pos=(x, 0, z))
    await lv.mesh("Wall", "wall", "stone", (0, 0, -34))
    for i, x in enumerate((-13.5, 13.5)):
        await lv.mesh(f"Tower{i}", "tower", "stone", (x, 0, -34))
        await lv.mesh(f"TowerRoof{i}", "tower_roof", pos=(x, 0, -34))
    rnd = random.Random(3)
    for i in range(22):
        side = -1 if i % 2 else 1
        await lv.mesh(f"Tree{i}", "tree", "tree", (side * (11 + rnd.random() * 9), 1.2 + rnd.random(), 4 - i * 1.7), ("CUTOUT",))
    for i, z in enumerate((-11, -27)):
        await lv.mesh(f"Flags{i}", "flags", "flags", (0, 2.5, z), ("CUTOUT",), lit=False)
        for x in (-5, 5):
            await lv.mesh(f"Pole{i}_{x}", "pole", pos=(x, 0, z))
    for i, (x, z) in enumerate(((-2, -3), (1.5, -5), (-1, -9), (0.5, -13), (0, -17), (3, -19), (-3.5, -21), (0, -29))):
        await lv.mesh(f"Gem{i + 1}", "gem", pos=(x, 0.25, z), lit=False)
    await lv.person("hero", (0, 0, 2))
    await lv.shadow("HeroShadow", (0, 0.03, 2))
    lv.text("HudGems", "GEMAS 0/8", "top_left", (28, 48), 36, [1.0, 0.82, 0.2, 1])
    lv.text("HudHelp", "FLECHAS mover  ESPACIO saltar  1 2 3 4 nivel  L idioma", "bottom_left", (24, -44), 18, [1, 1, 1, 1])
    await ed.call("set_properties", scene=lv.scene, entity=camera, values={"transform": {"position": [0, 3.1, 8.2]}, "camera": {"target": [0, 1, 0.5]}})
    await save(ed, lv, "Aldea", 0)
    return lv


async def race(ed):
    lv, camera = await level(ed, "Carrera", "CarreraGame", [0.28, 0.72, 0.90], 0.7, 1.0,
                             ([0.62, 0.78, 0.86], 35.0, 110.0), {})
    await lv.mesh("Horizon", "horizon_far", "hills", features=("CUTOUT",), lit=False)
    await lv.mesh("Road", "road", "road")
    await lv.mesh("Verge", "verge", "grass")
    await lv.mesh("Infield", "infield", "grass")
    await lv.mesh("Rail", "rail", "kerb")
    await lv.mesh("StandWall", "stand_wall", "plaster")
    await lv.mesh("Stands", "stands", "crowd", lit=False)
    for i, a in enumerate((0.55, 1.7, 3.4, 4.9)):
        x, z = 41.0 * math.cos(a), -29.0 * math.sin(a)
        await lv.mesh(f"Banner{i}", "banner", "banner", (x, 1.4, z), lit=False, rot=math.degrees(math.atan2(34 * math.sin(a), 22 * math.cos(a))))
    rnd = random.Random(9)
    for i in range(30):
        a = math.pi + math.pi * i / 30 + rnd.random() * 0.05
        await lv.mesh(f"Tree{i}", "tree", "tree", ((43 + rnd.random() * 4) * math.cos(a), 0, -(31 + rnd.random() * 4) * math.sin(a)), ("CUTOUT",))
    for name, model, pos in (("Car", "car_blue", (34, 0, 0)), ("Rival1", "car_green", (32, 0, -4)), ("Rival2", "car_red", (36, 0, -7))):
        await lv.mesh(name, model, pos=pos)
    await lv.shadow("CarShadow", (34, 0.04, 0), (1.7, 1, 2.8))
    orange, white = [1.0, 0.55, 0.1, 1], [1, 1, 1, 1]
    lv.text("HudLap", "VUELTA 1/3", "top_left", (28, 24), 36, orange)
    lv.text("HudTime", "TIEMPO 0:00.00", "top_left", (28, 72), 27, white)
    lv.text("HudPos", "3RO", "top_center", (-50, 24), 54, orange)
    lv.text("HudSpeed", "  0 KM/H", "bottom_right", (-30, -60), 45, white)
    lv.text("HudHelp", "FLECHAS conducir  1 2 3 4 nivel  L idioma", "bottom_center", (0, -16), 18, white)
    for i in range(28):
        a = math.tau * i / 28
        lv.text(f"Map{i}", ".", "bottom_left", (110 + 62 * math.cos(a), -100 - 40 * math.sin(a)), 36, white)
    lv.text("MapDot", "o", "bottom_left", (172, -100), 36, [1.0, 0.2, 0.15, 1])
    await ed.call("set_properties", scene=lv.scene, entity=camera, values={"transform": {"position": [34, 2.7, 6.5]}, "camera": {"target": [34, 0.9, -3]}})
    await save(ed, lv, "Carrera", 1)
    return lv


async def basement(ed):
    lv, camera = await level(ed, "Sotano", "SotanoGame", [0.0, 0.0, 0.0], 0.07, 0.0,
                             ([0.01, 0.01, 0.02], 8.0, 24.0), {"barsX": [0.02, 0, 0, 0], "barsY": [0.02, 0, 0, 0]})
    await lv.mesh("Floor", "floor_tiles", "tiles")
    await lv.mesh("Walls", "walls", "plaster")
    for i, (x, z, r) in enumerate(((-4.2, 1.5, 90), (-4.2, -2.5, 90), (3.2, -8.2, 0))):
        await lv.mesh(f"Desk{i}", "desk", "planks", (x, 0, z), rot=r)
        await lv.mesh(f"Clutter{i}", "clutter", pos=(x, 0, z), rot=r)
        await lv.mesh(f"Chair{i}", "chair", pos=(x + (1.0 if r else 0), 0, z + (0 if r else 1.0)), rot=r + 20)
    await lv.mesh("Cabinet", "cabinet", pos=(-1.6, 0, -8.5))
    await lv.mesh("Console", "console", "console", (-1.6, 1.3, -8.95), lit=False)
    for i, (x, z) in enumerate(((4.4, -3), (4.3, -4), (4.45, 2.2))):
        await lv.mesh(f"Barrel{i}", "barrel", pos=(x, 0, z))
    await lv.mesh("FlameA", "fire", "fire", (0.2, 1.1, -8.45), ("SEMI_ADD",))
    await lv.mesh("FlameB", "fire", "fire", (4.4, 1.1, -3), ("SEMI_ADD",), scale=(0.8, 1, 0.8))
    for name, pos, colour, power, reach in (("FireLightA", (0.2, 2.0, -7.8), [1.0, 0.45, 0.2], 2.2, 7.0),
                                            ("FireLightB", (3.8, 2.0, -3), [1.0, 0.5, 0.2], 1.6, 6.0),
                                            ("Lamp", (-1.5, 3.4, 2.0), [0.8, 0.85, 1.0], 1.5, 9.0),
                                            ("DeskLamp", (-3.5, 2.6, -2.5), [1.0, 0.85, 0.6], 1.1, 5.0)):
        values = {"light": {"color": colour, "intensity": power, "range": reach}}
        if name.startswith("Fire"):
            values["light"]["effect"] = "fire"
        await lv.make(name, "point_light", pos, values)
    await lv.person("officer", (0, 0, 2.5))
    await lv.person("creature", (-1.5, 0, -6.5), name="Creature")
    await lv.shadow("HeroShadow", (0, 0.03, 2.5))
    await lv.shadow("CreatureShadow", (-1.5, 0.03, -6.5))
    await lv.mesh("Flash", "fire", "flash", (0, 1.35, 1.6), ("SEMI_ADD",), scale=(0.7, 0.6, 0.7))
    lv.text("HudAmmo", "BALAS 15", "bottom_right", (-30, -50), 36, [0.9, 0.9, 0.8, 1])
    lv.text("HudState", "ESTADO: BIEN", "top_left", (36, 32), 27, [0.4, 1.0, 0.5, 1])
    lv.text("HudHelp", "FLECHAS girar y andar  ESPACIO disparar  1 2 3 4  L idioma", "bottom_left", (30, -34), 18, [0.8, 0.8, 0.8, 1])
    await ed.call("set_properties", scene=lv.scene, entity=camera, values={"transform": {"position": [4.6, 3.6, 5.6]}, "camera": {"target": [-0.8, 0.8, 0]}})
    await save(ed, lv, "Sotano", 2)
    return lv


async def manor(ed):
    lv, camera = await level(ed, "Mansion", "MansionGame", [0.07, 0.12, 0.32], 0.62, 0.85,
                             ([0.22, 0.24, 0.40], 20.0, 95.0), {"barsY": [0.04, 0, 0, 0]})
    await lv.mesh("SkyDome", "sky_dome", "sky", features=(), lit=False)
    await lv.mesh("Lawn", "lawn", "grass")
    await lv.mesh("Walk", "walk", "cobble")
    await lv.mesh("Walls", "manor_walls", "manor_wall")
    await lv.mesh("Roof", "manor_roof", "shingles")
    await lv.mesh("Trim", "manor_trim")
    await lv.mesh("Door", "door", "door", (0, 0.35, -7.96))
    await lv.mesh("Windows", "windows", "window", lit=False)
    await lv.mesh("Fence", "fence")
    rnd = random.Random(12)
    for i in range(18):
        side = -1 if i % 2 else 1
        kind = "oak" if i % 3 == 0 else "pine"
        await lv.mesh(f"Tree{i}", kind, kind, (side * (11 + rnd.random() * 6), 0, 9 - i * 1.55), ("CUTOUT",))
    for i, x in enumerate((-8.4, -6.8, -5.4, -2.4, 2.4, 5.4, 6.8, 8.4)):
        await lv.mesh(f"Bush{i}", "bush", "bush", (x, 0, -6.4), ("CUTOUT",))
    for i, x in enumerate((-3.2, 3.2)):
        await lv.mesh(f"Lamp{i}", "lamp", pos=(x, 0, -3), lit=False)
        await lv.make(f"LampLight{i}", "point_light", (x, 3.0, -2.6),
                      {"light": {"color": [1.0, 0.72, 0.38], "intensity": 2.0, "range": 7.0}})
    for i, (kind, name) in enumerate((("hero", "Hero"), ("officer", "Officer"), ("survivor", "Survivor"), ("creature", "Creature"))):
        x = -2.4 + i * 1.6
        # they face the first camera, on +Z
        await lv.person(kind, (x, 0, 0), name=name, rot=180)
        await lv.shadow(f"{name}Shadow", (x, 0.03, 0))
    lv.text("HudTitle", "PERSONAJES", "top_left", (28, 40), 36, [1.0, 0.85, 0.4, 1])
    lv.text("HudHelp", "FLECHAS girar y acercar  1 2 3 4 nivel  L idioma", "bottom_left", (24, -40), 18, [1, 1, 1, 1])
    await ed.call("set_properties", scene=lv.scene, entity=camera, values={"transform": {"position": [0, 2.7, 8.5]}, "camera": {"target": [0, 1.15, 0]}})
    await save(ed, lv, "Mansion", 3)
    return lv


async def main(out: Path):
    async with Editor(create=True, name="PS1 Demo") as ed:
        textures(ed.project / "assets" / "ps1")
        mansion.textures(ed.project / "assets" / "ps1")
        models(ed.project / "assets" / "ps1")
        mansion.models(ed.project / "assets" / "ps1")
        lua_dir = ed.project / "lua"
        lua_dir.mkdir(exist_ok=True)
        for module in ("common.lua", "ps1cam.lua"):
            shutil.copy(HERE / "lua" / module, lua_dir / module)
        await ed.call("set_project_settings", values={
            "player.product_name": "PS1 Demo", "player.window_title": "PS1 Demo - engi",
            "player.window_width": 960, "player.window_height": 720})
        shots = out.parent / "shots_demo"
        shots.mkdir(parents=True, exist_ok=True)
        await ed.call("configure_game_view", aspect="4:3")
        for name, builder in (("Aldea", village), ("Carrera", race), ("Sotano", basement), ("Mansion", manor)):
            await builder(ed)
            opened = await ed.call("open_scene", scene=f"{name}.scene", close_previous=True, unsaved="discard")
            print("opened", name, opened.get("scene", opened))
            await ed.screenshot(view="game", path=shots / f"{name}.png", max_width=960, scene=f"{name}.scene")
            await ed.call("play", action="start", scene=f"{name}.scene")
            await asyncio.sleep(4)
            await ed.screenshot(view="game", path=shots / f"{name}_play.png", max_width=960)
            await ed.call("play", action="stop")
        for entry in await ed.console_since(None):
            if entry.get("type") in ("error", "warning"):
                print(entry.get("type"), entry.get("message", "")[:300])
        shutil.copytree(ed.project, out, dirs_exist_ok=True, ignore=shutil.ignore_patterns(".jasperengine", "build"))


if __name__ == "__main__":
    asyncio.run(main(Path(sys.argv[1]).resolve()))
