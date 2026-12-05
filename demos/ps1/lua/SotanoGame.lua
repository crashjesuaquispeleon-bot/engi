local common = require("common")

---@class SotanoGame : ScriptInstance
local SotanoGame = {}

-- the fixed cameras, chosen by where the player stands
local SHOTS = {
    { maxZ = 100, minZ = 0.5, eye = { 4.6, 3.6, 5.6 }, target = { -0.8, 0.8, 0 } },
    { maxZ = 0.5, minZ = -4, eye = { -4.7, 3.3, 1.8 }, target = { 1.0, 0.8, -2.8 } },
    { maxZ = -4, minZ = -100, eye = { 4.5, 3.2, -2.5 }, target = { -1.0, 0.8, -7 } },
}

function SotanoGame:init()
    self.go = GameObject(self.scene, self.entity)
    self.cam = Camera(self.scene, self.entity)
    RegisterEngineEvent(self, "onUpdate")
end

function SotanoGame:start()
    self.hero = GameObject.find("Hero")
    self.shadow = GameObject.find("HeroShadow")
    self.legs = { GameObject.find("Hero/LegL"), GameObject.find("Hero/LegR") }
    self.enemy = GameObject.find("Creature")
    self.enemyShadow = GameObject.find("CreatureShadow")
    self.flash = GameObject.find("Flash")
    self.flames = { GameObject.find("FlameA"), GameObject.find("FlameB") }
    self.flash:setActive(false)
    self.hud = common.label("HudAmmo")
    self.state = common.label("HudState")
    self.x, self.z, self.heading, self.time = 0, 2.5, 0, 0
    self.ammo, self.health, self.cooldown, self.flashTime = 15, 100, 0, 0
    self.ex, self.ez, self.hits, self.down = -1.5, -6.5, 0, 0
end

function SotanoGame:shoot()
    if self.ammo == 0 then
        self.ammo = 15 -- reload
        self.cooldown = 1.0
        return
    end
    self.ammo = self.ammo - 1
    self.cooldown, self.flashTime = 0.35, 0.08
    local fx, fz = common.forward(self.heading)
    local dx, dz = self.ex - self.x, self.ez - self.z
    local along = dx * fx + dz * fz
    if self.down <= 0 and along > 0 and math.abs(dx * fz - dz * fx) < 0.8 then
        self.hits = self.hits + 1
        self.ex, self.ez = self.ex + fx * 0.25, self.ez + fz * 0.25
        if self.hits >= 5 then self.down, self.hits = 4, 0 end
    end
end

function SotanoGame:onUpdate()
    common.switchLevel()
    local dt = math.min(Engine.deltatime, 0.05)
    self.time = self.time + dt
    local turn = common.axis("right", "left", "d", "a")
    local walk = common.axis("down", "up", "s", "w")
    self.heading = self.heading + turn * 150 * dt
    local fx, fz = common.forward(self.heading)
    local speed = walk > 0 and 2.8 or walk < 0 and -1.6 or 0
    self.x = math.max(-4.2, math.min(4.2, self.x + fx * speed * dt))
    self.z = math.max(-8.3, math.min(4.2, self.z + fz * speed * dt))
    self.hero.position = Vector3(self.x, 0, self.z)
    common.face(self.hero, self.heading)
    self.shadow.position = Vector3(self.x, 0.03, self.z)
    local step = walk ~= 0 and math.sin(self.time * 8) * 32 or 0
    common.swing(self.legs[1], step)
    common.swing(self.legs[2], -step)

    self.cooldown = self.cooldown - dt
    if Input.getKeyDown("space") and self.cooldown <= 0 then self:shoot() end
    self.flashTime = self.flashTime - dt
    self.flash:setActive(self.flashTime > 0)
    self.flash.position = Vector3(self.x + fx * 0.85, 1.35, self.z + fz * 0.85)
    common.face(self.flash, self.heading + 45)

    -- the creature walks to the player; down for a while after five hits
    if self.down > 0 then
        self.down = self.down - dt
        self.enemy.rotation = Quaternion.angleAxis(-90, Vector3(1, 0, 0))
        self.enemy.position = Vector3(self.ex, 0.25, self.ez)
        if self.down <= 0 then self.ex, self.ez = -2.5, -7.5 end
    else
        local dx, dz = self.x - self.ex, self.z - self.ez
        local distance = math.sqrt(dx * dx + dz * dz)
        if distance > 1.1 then
            self.ex, self.ez = self.ex + dx / distance * 0.7 * dt, self.ez + dz / distance * 0.7 * dt
        else
            self.health = math.max(0, self.health - 18 * dt)
        end
        self.enemy.position = Vector3(self.ex, math.abs(math.sin(self.time * 4)) * 0.06, self.ez)
        common.face(self.enemy, math.deg(math.atan(-dx, -dz)))
    end
    self.enemyShadow.position = Vector3(self.ex, 0.03, self.ez)
    if self.health == 0 and Input.getKeyDown("return") then SceneManager.loadScene("Sotano") end

    for i, flame in ipairs(self.flames) do
        local s = 1 + 0.25 * math.sin(self.time * (17 + i * 6)) + 0.1 * math.sin(self.time * 41)
        flame.scale = Vector3(1, s, 1)
    end

    self.hud.text = "BALAS " .. self.ammo
    self.state.text = self.health == 0 and "HAS CAIDO - ENTER" or self.health > 60 and "ESTADO: BIEN"
        or self.health > 25 and "ESTADO: CUIDADO" or "ESTADO: PELIGRO"
    for _, shot in ipairs(SHOTS) do
        if self.z <= shot.maxZ and self.z > shot.minZ then
            local e, t = shot.eye, shot.target
            common.camera(self, e[1], e[2], e[3], t[1], t[2], t[3])
        end
    end
end

return SotanoGame
