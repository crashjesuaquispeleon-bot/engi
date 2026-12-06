local common = require("common")
local ps1cam = require("ps1cam")

local RX, RZ, HALF = 34, 22, 4.5 -- the track: an ellipse and its half width
local LAPS = 3
local TAU = 2 * math.pi

---@class CarreraGame : ScriptInstance
local CarreraGame = {}

local function place(angle, lane)
    return (RX + lane) * math.cos(angle), -(RZ + lane) * math.sin(angle)
end

local function headingAt(angle)
    return math.deg(math.atan(RX * math.sin(angle), RZ * math.cos(angle)))
end

local function clock(t)
    return string.format("%d:%02d.%02d", math.floor(t / 60), math.floor(t % 60), math.floor(t * 100 % 100))
end

function CarreraGame:init()
    self.go = GameObject(self.scene, self.entity)
    self.cam = Camera(self.scene, self.entity)
    RegisterEngineEvent(self, "onUpdate")
end

function CarreraGame:start()
    common.setStatic("help_carrera")
    self.car = GameObject.find("Car")
    self.shadow = GameObject.find("CarShadow")
    self.rivals = {
        { object = GameObject.find("Rival1"), angle = 0.16, lane = -2, speed = 15.5 },
        { object = GameObject.find("Rival2"), angle = 0.30, lane = 2, speed = 14.2 },
    }
    for _, r in ipairs(self.rivals) do r.total = r.angle end
    self.hudLap, self.hudPos = common.label("HudLap"), common.label("HudPos")
    self.hudTime, self.hudSpeed = common.label("HudTime"), common.label("HudSpeed")
    self.dot = GameObject.find("MapDot")
    self.mapX, self.mapY = self.dot.position.x, self.dot.position.y
    self.x, self.z = place(0, 0)
    self.heading, self.speed, self.total, self.time = headingAt(0), 0, 0, 0
    self.angle = 0
end

function CarreraGame:onUpdate()
    common.switchLevel()
    local dt = math.min(Engine.deltatime, 0.05)
    local gas = common.axis("down", "up", "s", "w")
    local steer = common.axis("right", "left", "d", "a")
    local done = self.total >= LAPS * TAU
    if not done then self.time = self.time + dt end
    if gas > 0 then
        self.speed = math.min(24, self.speed + 9 * dt)
    elseif gas < 0 then
        self.speed = math.max(-5, self.speed - 20 * dt)
    else
        self.speed = self.speed * (1 - 0.7 * dt)
    end
    self.heading = self.heading + steer * 95 * dt * math.max(-1, math.min(1, self.speed / 8))
    local fx, fz = common.forward(self.heading)
    self.x, self.z = self.x + fx * self.speed * dt, self.z + fz * self.speed * dt

    -- keep the car between the guard rails
    local angle = math.atan(-self.z / RZ, self.x / RX)
    local cx, cz = place(angle, 0)
    local off = math.sqrt((self.x - cx) ^ 2 + (self.z - cz) ^ 2)
    if off > HALF then
        self.x, self.z = cx + (self.x - cx) * HALF / off, cz + (self.z - cz) * HALF / off
        self.speed = self.speed * (1 - 1.5 * dt)
    end
    local turned = (angle - self.angle + math.pi) % TAU - math.pi
    self.angle, self.total = angle, self.total + turned

    self.car.position = Vector3(self.x, 0, self.z)
    common.face(self.car, self.heading)
    self.shadow.position = Vector3(self.x, 0.04, self.z)
    common.face(self.shadow, self.heading)

    local position = 1
    for _, r in ipairs(self.rivals) do
        local step = r.speed / ((RX + RZ) / 2) * dt
        r.angle, r.total = (r.angle + step) % TAU, r.total + step
        local x, z = place(r.angle, r.lane)
        r.object.position = Vector3(x, 0, z)
        common.face(r.object, headingAt(r.angle))
        if r.total > self.total then position = position + 1 end
    end

    local lap = math.max(1, math.min(LAPS, math.floor(self.total / TAU) + 1))
    self.hudLap.text = done and common.text("finish") or common.text("lap", lap, LAPS)
    self.hudPos.text = common.text("ordinal")[position] or tostring(position)
    self.hudTime.text = common.text("time", clock(self.time))
    self.hudSpeed.text = common.text("speed", math.floor(math.abs(self.speed) * 8))
    self.dot.position = Vector3(self.mapX + self.x / RX * 62, self.mapY + self.z / RZ * 40, 0)

    ps1cam.chase(self, self.x, self.z, fx, fz)
end

return CarreraGame
