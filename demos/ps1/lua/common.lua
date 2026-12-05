-- shared by the levels of the PS1 demo
local common = {}

function common.switchLevel()
    if Input.getKeyDown("1") then SceneManager.loadScene("Aldea") end
    if Input.getKeyDown("2") then SceneManager.loadScene("Carrera") end
    if Input.getKeyDown("3") then SceneManager.loadScene("Sotano") end
    if Input.getKeyDown("4") then SceneManager.loadScene("Mansion") end
    if Input.getKeyDown("escape") then System.quit() end
end

-- -1, 0 or 1 from the arrows or WASD
function common.axis(negative, positive, altNegative, altPositive)
    local v = 0
    if Input.getKey(negative) or Input.getKey(altNegative) then v = v - 1 end
    if Input.getKey(positive) or Input.getKey(altPositive) then v = v + 1 end
    return v
end

-- models face -Z: heading 0 looks away from the first camera, positive turns left
function common.forward(heading)
    local r = math.rad(heading)
    return -math.sin(r), -math.cos(r)
end

function common.face(object, heading)
    object.rotation = Quaternion.angleAxis(heading, Vector3(0, 1, 0))
end

function common.swing(object, degrees)
    object.rotation = Quaternion.angleAxis(degrees, Vector3(1, 0, 0))
end

function common.camera(self, x, y, z, tx, ty, tz)
    self.go.position = Vector3(x, y, z)
    self.cam.target = Vector3(tx, ty, tz)
end

function common.label(name)
    local object = GameObject.find(name)
    return Text(object.scene, object.entity)
end

return common
