# 13. Mods

Un **mod** es una carpeta que el jugador copia dentro de tu juego para cambiarlo, como en
Minecraft Java. Puede sustituir archivos (imágenes, sonidos, scripts) y añadir código Lua.

## Activarlo (tú, como creador)

1. En el editor abre **Project Settings** y busca la sección **Scripting**.
2. Marca **Mod Support** (**Soporte de mods**).
3. Exporta el juego para Windows o Linux.

Si no lo marcas, el juego no carga ningún mod.

> **Cuidado:** un mod puede ejecutar cualquier cosa que tu juego pueda ejecutar. No es una zona
> aislada. Avisa a tus jugadores de que instalen solo mods de confianza, y no lo actives en juegos
> con cuentas, compras o tablas de puntuación.

## Hacer un mod (el jugador)

Junto a la carpeta `assets` del juego exportado, crea esto:

```
mods/
  mi-mod/
    mod.json
    mod.lua
    assets/
    lua/
```

`mod.json` (puede ser simplemente `{}`):

```json
{
    "name": "Mi mod",
    "version": "1.0",
    "priority": 0,
    "enabled": true
}
```

### Cambiar una imagen o un sonido

Busca el archivo en la carpeta `assets` del juego y copia el tuyo en `mi-mod/assets` con **la misma
ruta y el mismo nombre**. Ejemplo: `assets/fondo.png` se sustituye con `mi-mod/assets/fondo.png`.

### Añadir código

`mod.lua` se ejecuta al arrancar el juego:

```lua
local mod = {}

function mod:onUpdate()
    -- esto corre en cada fotograma
end

RegisterEngineEvent(mod, "onUpdate")

print("Mi mod está cargado")
```

### Varios mods

Si dos mods cambian el mismo archivo, gana el de `priority` más alta. Para apagar un mod pon
`"enabled": false` o borra su carpeta. Los cambios se ven al reiniciar el juego.

## Crear cosas nuevas

Un mod puede traer archivos que el juego no tiene (imágenes, modelos 3D `.glb`/`.gltf`/`.obj`,
sonidos, scripts) y crear con ellos objetos, personajes y niveles. Guarda tus archivos en una
carpeta propia (`assets/mods/mi-mod/`) para no chocar con otros mods.

### Un personaje y música nuevos

```lua
local enemigo = {}

function enemigo:onSceneLoaded()
    self.cuerpo = Model(Engine.scene)
    self.cuerpo:loadModel("mods/mi-mod/enemigo.glb")
    self.x = 0

    self.musica = AudioSource(Engine.scene)
    self.musica:loadSound("mods/mi-mod/tema.mp3")
    self.musica:play()
end

function enemigo:onUpdate()
    if self.cuerpo then
        self.x = self.x + Engine.deltatime      -- avanza solo
        self.cuerpo:setPosition(self.x, 0, 0)
    end
end

RegisterEngineEvent(enemigo, "onSceneLoaded")
RegisterEngineEvent(enemigo, "onUpdate")
```

### Un escenario nuevo

```lua
local nivel   -- guárdalo en una variable, o Lua lo borra

SceneManager.registerScene(9001, "NivelDelMod", function()
    nivel = Scene()
    local suelo = Primitive(nivel)
    suelo:createBox(10, 1, 10)
    Engine.scene = nivel
end)
```

Para entrar: `SceneManager.loadScene("NivelDelMod")`, desde un botón o un evento (no al principio
de `mod.lua`, porque después se carga el primer escenario del juego).

### Reutilizar cosas del juego

Usa su ruta o su nombre, por ejemplo `GameObject.instantiate("Enemigo")` para copiar un prefab.
Solo están las cosas que el juego exportado usa.

## Que un mod tenga su propia API

Una **API** es un conjunto de funciones que un mod ofrece para que otros las usen. Se crea
devolviendo una tabla al final de `mod.lua`:

```lua
-- mods/clima/mod.lua
local api = {}

function api.ponerLluvia(activada)
    api.lloviendo = activada
    print("Lluvia: " .. tostring(activada))
end

return api
```

Otro mod la usa indicando en su `mod.json` que la necesita:

```json
{ "requires": ["clima"] }
```

y llamándola por el nombre de la carpeta:

```lua
Mods.get("clima").ponerLluvia(true)
```

Con `requires`, el mod `clima` se carga antes. Si falta o está apagado, el mod que lo necesita no
se carga y queda un aviso en el registro.

Los scripts del juego también pueden usarla, comprobando antes que exista:

```lua
local clima = Mods and Mods.get("clima")
if clima then clima.ponerLluvia(true) end
```

## Límites

- Los mods se hacen con archivos y código: no hay una pantalla del editor para crearlos, y no
  pueden añadir escenas ni prefabs guardados desde el editor.
- El botón **Play** del editor no carga mods: se prueban con el juego exportado.
- No hay menú dentro del juego para activarlos.
- En móvil y web no hay una forma práctica de añadirlos.

## Lo que este capítulo no pudo comprobar

No se probó con un juego exportado real. Tampoco se comprobó que todos los tipos de recurso se
sustituyan igual: algunos pueden cambiar de formato o de nombre al exportar.
