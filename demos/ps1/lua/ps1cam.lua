-- The camera styles of PlayStation-era games (docs/shaders/ps1-guia.es.md). Copy this file into a
-- project's lua folder; each function takes the camera script's `self` with self.go (the camera's
-- GameObject) and self.cam (its Camera).
local ps1cam = {}

local function place(self, eye, target)
    self.go.position = Vector3(eye[1], eye[2], eye[3])
    self.cam.target = Vector3(target[1], target[2], target[3])
end

local function mix(a, b, t)
    return { a[1] + (b[1] - a[1]) * t, a[2] + (b[2] - a[2]) * t, a[3] + (b[3] - a[3]) * t }
end

-- Survival horror: still shots, cut when the player enters another zone.
-- shots = { { minX, maxX, minZ, maxZ (each optional), eye = {x,y,z}, target = {x,y,z} }, ... }
function ps1cam.fixed(self, shots, x, z)
    for _, s in ipairs(shots) do
        if x >= (s.minX or -math.huge) and x < (s.maxX or math.huge)
            and z > (s.minZ or -math.huge) and z <= (s.maxZ or math.huge) then
            place(self, s.eye, s.target)
            return
        end
    end
end

-- Corridor platformer: the camera slides on an authored rail, driven by how far along the player is.
-- rail = { { at = z, eye = {...}, target = {...} }, ... } with `at` decreasing (forward is -Z).
-- sway: how much of the player's side step the camera follows.
function ps1cam.rail(self, rail, x, z, sway)
    local a, b = rail[1], rail[1]
    for i = 1, #rail - 1 do
        if z <= rail[i].at then a, b = rail[i], rail[i + 1] end
    end
    local t = a == b and 0 or math.max(0, math.min(1, (a.at - z) / (a.at - b.at)))
    local eye, target = mix(a.eye, b.eye, t), mix(a.target, b.target, t)
    eye[1], target[1] = eye[1] + x * (sway or 0.7), target[1] + x * (sway or 0.7)
    place(self, eye, target)
end

-- Racing: rigidly behind the car. fx, fz: the car's unit forward vector.
function ps1cam.chase(self, x, z, fx, fz, distance, height)
    distance, height = distance or 6.5, height or 2.7
    place(self, { x - fx * distance, height, z - fz * distance }, { x + fx * 3, 0.9, z + fz * 3 })
end

-- Third-person adventure: behind and above the player, catching up with a delay.
function ps1cam.follow(self, x, y, z, fx, fz, dt, distance, height)
    distance, height = distance or 5, height or 2.6
    local want = { x - fx * distance, y + height, z - fz * distance }
    local now = self.eyeNow or want
    self.eyeNow = mix(now, want, math.min(1, dt * 4))
    place(self, self.eyeNow, { x, y + 1.2, z })
end

return ps1cam
