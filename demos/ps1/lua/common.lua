-- shared by the levels of the PS1 demo
local common = {}

-- Texts in both languages. L switches and the choice is remembered (PlayerPrefs).
local TEXT = {
    es = {
        gems = "GEMAS %d/8", lap = "VUELTA %d/%d", finish = "META", time = "TIEMPO %s", speed = "%3d KM/H",
        ammo = "BALAS %d", fine = "ESTADO: BIEN", caution = "ESTADO: CUIDADO", danger = "ESTADO: PELIGRO", dead = "HAS CAIDO - ENTER",
        title = "PERSONAJES", ordinal = { "1RO", "2DO", "3RO" },
        help_aldea = "FLECHAS mover  ESPACIO saltar  1 2 3 4 nivel  L idioma",
        help_carrera = "FLECHAS conducir  1 2 3 4 nivel  L idioma",
        help_sotano = "FLECHAS girar y andar  ESPACIO disparar  1 2 3 4  L idioma",
        help_mansion = "FLECHAS girar y acercar  1 2 3 4 nivel  L idioma",
    },
    en = {
        gems = "GEMS %d/8", lap = "LAP %d/%d", finish = "FINISH", time = "TIME %s", speed = "%3d MPH",
        ammo = "AMMO %d", fine = "STATUS: FINE", caution = "STATUS: CAUTION", danger = "STATUS: DANGER", dead = "YOU FELL - ENTER",
        title = "CHARACTERS", ordinal = { "1ST", "2ND", "3RD" },
        help_aldea = "ARROWS move  SPACE jump  1 2 3 4 level  L language",
        help_carrera = "ARROWS drive  1 2 3 4 level  L language",
        help_sotano = "ARROWS turn and walk  SPACE shoot  1 2 3 4  L language",
        help_mansion = "ARROWS turn and zoom  1 2 3 4 level  L language",
    },
}

common.lang = PlayerPrefs.getString("ps1demo.lang", "es")
if not TEXT[common.lang] then common.lang = "es" end

-- text(key, ...): the key's text in the current language, filled with string.format
function common.text(key, ...)
    local s = TEXT[common.lang][key] or key
    if select("#", ...) > 0 then return string.format(s, ...) end
    return s
end

-- Texts that never change while playing: call it from start(), and it runs again on every switch.
function common.setStatic(helpKey, titleKey)
    common.staticHelp, common.staticTitle = helpKey, titleKey
    common.refreshStatic()
end

function common.refreshStatic()
    if common.staticHelp then
        local o = GameObject.find("HudHelp")
        if o then Text(o.scene, o.entity).text = common.text(common.staticHelp) end
    end
    if common.staticTitle then
        local o = GameObject.find("HudTitle")
        if o then Text(o.scene, o.entity).text = common.text(common.staticTitle) end
    end
end

function common.switchLevel()
    if Input.getKeyDown("l") then
        common.lang = common.lang == "es" and "en" or "es"
        PlayerPrefs.setString("ps1demo.lang", common.lang)
        PlayerPrefs.save()
        common.refreshStatic()
        common.langChanged = true
    end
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
