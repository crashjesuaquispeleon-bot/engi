local common = require("common")
local ps1cam = require("ps1cam")

-- the camera's rail along the village street: low at the start, higher through the stalls
local RAIL = {
    { at = 2, eye = { 0, 3.1, 8.2 }, target = { 0, 1.0, 0.5 } },
    { at = -8, eye = { 0, 3.8, -2.0 }, target = { 0, 0.8, -10 } },
    { at = -24, eye = { 0, 3.0, -17.5 }, target = { 0, 1.2, -26 } },
}

---@class AldeaGame : ScriptInstance
local AldeaGame = {}

function AldeaGame:init()
    self.go = GameObject(self.scene, self.entity)
    self.cam = Camera(self.scene, self.entity)
    RegisterEngineEvent(self, "onUpdate")
end

function AldeaGame:start()
    common.setStatic("help_aldea")
    self.hero = GameObject.find("Hero")
    self.shadow = GameObject.find("HeroShadow")
    self.legs = { GameObject.find("Hero/LegL"), GameObject.find("Hero/LegR") }
    self.arms = { GameObject.find("Hero/ArmL"), GameObject.find("Hero/ArmR") }
    self.hud = common.label("HudGems")
    self.gems = {}
    for i = 1, 8 do self.gems[i] = GameObject.find("Gem" .. i) end
    self.x, self.y, self.z, self.vy, self.heading, self.time, self.count = 0, 0, 2, 0, 0, 0, 0
end

function AldeaGame:onUpdate()
    common.switchLevel()
    local dt = math.min(Engine.deltatime, 0.05)
    self.time = self.time + dt
    local dx = common.axis("left", "right", "a", "d")
    local dz = common.axis("up", "down", "w", "s")
    local moving = dx ~= 0 or dz ~= 0
    if moving then
        local length = math.sqrt(dx * dx + dz * dz)
        self.x = math.max(-7, math.min(7, self.x + dx / length * 5 * dt))
        self.z = math.max(-24, math.min(4, self.z + dz / length * 5 * dt))
        self.heading = math.deg(math.atan(-dx, -dz))
    end
    if Input.getKeyDown("space") and self.y == 0 then self.vy = 6.5 end
    self.vy = self.vy - 18 * dt
    self.y = math.max(0, self.y + self.vy * dt)
    if self.y == 0 then self.vy = 0 end

    self.hero.position = Vector3(self.x, self.y, self.z)
    common.face(self.hero, self.heading)
    self.shadow.position = Vector3(self.x, 0.03, self.z)
    local step = moving and math.sin(self.time * 11) * 40 or 0
    common.swing(self.legs[1], step)
    common.swing(self.legs[2], -step)
    common.swing(self.arms[1], -step)
    common.swing(self.arms[2], step)

    for i, gem in pairs(self.gems) do
        local p = gem.position
        common.face(gem, self.time * 120 + i * 40)
        if math.abs(p.x - self.x) < 0.8 and math.abs(p.z - self.z) < 0.8 then
            gem:setActive(false)
            self.gems[i] = nil
            self.count = self.count + 1
        end
    end
    self.hud.text = common.text("gems", self.count)
    ps1cam.rail(self, RAIL, self.x, self.z)
end

return AldeaGame
