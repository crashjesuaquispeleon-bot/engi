local common = require("common")

---@class MansionGame : ScriptInstance
local MansionGame = {}

-- the character gallery: the camera circles the four, arrows turn it and move it closer
local NAMES = { "Hero", "Officer", "Survivor", "Creature" }

function MansionGame:init()
    self.go = GameObject(self.scene, self.entity)
    self.cam = Camera(self.scene, self.entity)
    RegisterEngineEvent(self, "onUpdate")
end

function MansionGame:start()
    common.setStatic("help_mansion", "title")
    self.cast = {}
    for i, name in ipairs(NAMES) do
        self.cast[i] = {
            arms = { GameObject.find(name .. "/ArmL"), GameObject.find(name .. "/ArmR") },
            body = GameObject.find(name .. "/Body"),
        }
    end
    self.angle, self.distance, self.time = 0, 8.5, 0
end

function MansionGame:onUpdate()
    common.switchLevel()
    local dt = math.min(Engine.deltatime, 0.05)
    self.time = self.time + dt
    local turn = common.axis("left", "right", "a", "d")
    local near = common.axis("up", "down", "w", "s")
    self.angle = self.angle + (turn ~= 0 and turn * 70 or math.cos(self.time * 0.25) * 6) * dt
    self.distance = math.max(3.5, math.min(14, self.distance + near * 5 * dt))
    local r = math.rad(self.angle)
    common.camera(self, math.sin(r) * self.distance, 1.2 + self.distance * 0.18, math.cos(r) * self.distance, 0, 1.15, 0)
    -- idle: arms sway a little (the officer and the creature hold theirs forward)
    for i, one in ipairs(self.cast) do
        local sway = math.sin(self.time * 2 + i) * ((i == 2 or i == 4) and 2 or 5)
        common.swing(one.arms[1], sway)
        common.swing(one.arms[2], -sway)
    end
end

return MansionGame
