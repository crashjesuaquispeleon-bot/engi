# Capítulo 3. Programar con Lua desde cero

Lua es un lenguaje pequeño. Aquí aprendes lo mínimo de Lua y cómo se conecta con el motor.

## 3.1 Lua en 10 minutos

```lua
-- ejemplo del manual
local vidas = 3              -- una variable (local: solo vale aquí)
local nombre = "Ana"         -- texto
local rapido = true          -- verdadero/falso

if vidas > 0 then
    print("quedan vidas")
elseif vidas == 0 then
    print("fin")
else
    print("error")
end

for i = 1, 5 do              -- repite con i = 1,2,3,4,5
    vidas = vidas + 1
end

local lista = { 10, 20, 30 } -- una lista (empieza en 1)
for i, valor in ipairs(lista) do
    -- i es la posición, valor el elemento
end

local function sumar(a, b)   -- una función
    return a + b
end
```

Reglas útiles:

- Comentario de línea: `--`.
- Distinto se escribe `~=`; "y", "o", "no" son `and`, `or`, `not`.
- Unir textos: `"a" .. "b"`.
- Las listas empiezan en **1**, no en 0.
- Una variable sin `local` es global: evítalo.

## 3.2 Tu primer script

1. En la **Project window**: **+ > Lua Script** (o **Assets > Create > Lua Script**). Pide un nombre: por
   ejemplo `Girar`.
2. Se abre en el editor de código. Escribe:

```lua
-- ejemplo del manual (basado en el script de la documentación)
---@class Girar : ScriptInstance
local Girar = {
    properties = {
        { name = "velocidad", displayName = "Velocidad", type = "float", default = 90.0 },
    }
}

function Girar:init()
    self.go = GameObject(self.scene, self.entity)
    RegisterEngineEvent(self, "onUpdate")
end

function Girar:onUpdate()
    Log.print("girando")
end

return Girar
```

3. Selecciona un GameObject, en el Inspector pulsa **Add Component > Script** (o **Add Script**) y elige
   `Girar`. También sirve arrastrar el archivo desde la Project window al objeto.
4. Pulsa **Play** y abre la **Console**: debe repetirse "girando".

Qué deberías ver: el mensaje repitiéndose en la Console cada fotograma. (Se puede escribir un mensaje
cada fotograma; quítalo en cuanto compruebes que funciona.)

## 3.3 Cómo es un script del motor

- Es un archivo que **devuelve una tabla** (`return Girar`).
- `self.scene` es la escena y `self.entity` es el **número** del GameObject, no un objeto. Para usarlo,
  envuélvelo: `GameObject(self.scene, self.entity)`.
- `properties` declara los campos que aparecen en el Inspector (tipos: bool, int, float, string,
  vector2/3/4, color3/color4, prefab, entity, o el nombre de una clase como Sprite o Text). Se leen como
  `self.velocidad`.
- Atributos de propiedad opcionales: `min`, `max`, `step`, `tooltip`, `header`, `multiline`,
  `required`, enumeraciones con `options`.
- `init` corre una vez al crearse. `RegisterEngineEvent(self, "onUpdate")` pide que se llame a
  `onUpdate` cada fotograma. Otros eventos: `onFixedUpdate`, `onPostUpdate`, `onKeyDown`,
  `onMouseDown`, `onTouchStart`... Define el método **antes** de registrarlo.
- `onDestroy` se llama al destruir el GameObject.
- Colisiones y triggers: `onCollisionEnter`, `onTriggerEnter` y sus variantes 2D (capítulo 7).
- No existen en este Lua: `on_start`, `getComponent` ni `setProperty`.

## 3.4 Mover un objeto

```lua
-- ejemplo del manual (patrón de la documentación: la posición es una copia, se reasigna)
function Girar:onUpdate()
    local p = self.go.position
    local dx = 0
    if Input.isKeyPressed(Input.KEY_RIGHT) then dx = dx + 1 end
    if Input.isKeyPressed(Input.KEY_LEFT)  then dx = dx - 1 end
    self.go.position = Vector3(p.x + dx * 3 * Engine.deltatime, p.y, p.z)
end
```

- `self.go.position` devuelve una **copia**: hay que reasignarla.
- `Engine.deltatime` son los segundos del último fotograma: multiplicar por él hace que la velocidad no
  dependa de los fotogramas por segundo.
- Muchos valores son **propiedades**, no métodos (`go.position`, `Engine.deltatime`). Un método que no
  existe da "attempt to call a nil value".

## 3.5 Entrada

| Pregunta | Función |
|---|---|
| ¿Está pulsada ahora? | `Input.isKeyPressed(tecla)` o `Input.getKey(tecla)` |
| ¿Se acaba de pulsar? | `Input.getKeyDown(tecla)` |
| ¿Se acaba de soltar? | `Input.getKeyUp(tecla)` |
| Movimiento del ratón | `Input.getMouseDelta()` |
| Ejes estilo Unity | `Input.getAxis("Horizontal")`, `Input.getButtonDown("Jump")` |

Una tecla es un código `Input.KEY_*` o un nombre (`"space"`, `"a"`, `"gamepad_a"`).

## 3.6 Tiempo y temporizadores

```lua
-- ejemplo del manual (forma documentada)
Timer.after(2.0, function() Log.print("pasaron 2 segundos") end, { owner = self })
Timer.every(0.5, function(t) Log.print("tic") end, { count = 10, owner = self })
```

## 3.7 Crear y destruir objetos

`GameObject.instantiate(prefab, scene, posición, rotación)` crea una copia de un prefab. Para destruir:
`GameObject.destroy(objeto)` (ocurre al final del fotograma). En el script, un campo
`{ name = "bala", type = "Prefab" }` permite arrastrar el prefab en el Inspector.

## 3.8 Mensajes y errores

- `Log.print`, `Log.warn` y `Log.error` aceptan **una** cadena: junta con `..`.
- Los errores salen en la **Console**; el mensaje trae el archivo y la línea.
- Al guardar un script **durante Play**, se recarga en caliente y conserva las instancias; un archivo con
  error mantiene el código anterior en marcha.

## 3.9 Cambiar de escena y guardar valores

- `SceneManager.loadScene(nombreOId)` carga otra escena.
- `PlayerPrefs.getInt/setInt/getString/setString/save`: ajustes pequeños (volumen, idioma).
- Partidas guardadas: capítulo 10.

## 3.10 Cómo buscar un nombre de la API

1. `docs/mcp/guide/lua-api.md`: el índice completo (muy largo; busca con la función de búsqueda del
   editor de texto).
2. Cada proyecto tiene stubs en `.jasperengine/engine-api/lua/` que dan autocompletado.
3. `---@class Nombre : ScriptInstance` sobre el módulo ayuda a lua-language-server a avisar de erratas.
4. Si no estás seguro de que exista un método, **no lo inventes**: búscalo antes.

## Errores frecuentes

| Mensaje o síntoma | Causa | Solución |
|---|---|---|
| `attempt to call a nil value` | método que no existe | buscarlo en `lua-api.md` |
| `self.entity:...` falla | `entity` es un número | `GameObject(self.scene, self.entity)` |
| El objeto no se mueve | no reasignaste `position` | asigna el `Vector3` nuevo |
| `onUpdate` no se llama | falta `RegisterEngineEvent` o el método se definió después | registra y define antes |
| El Inspector no muestra campos | el archivo no tiene tabla `properties` o no carga | revisa la sintaxis y la Console |
| Un número de lista no existe | contaste desde 0 | las listas empiezan en 1 |

## Lo que este capítulo no pudo comprobar

- Los scripts de ejemplo del manual no se ejecutaron. Siguen los patrones de la documentación, pero
  conviene probarlos.
- Los nombres exactos de **Add Component > Script** y **Add Script** en el menú real.
- Que `GameObject.destroy` acepte exactamente un `GameObject` envuelto (confirmarlo en `lua-api.md`).

## Fuentes en el repositorio

`docs/mcp/guide/lua-scripting.md`, `docs/mcp/guide/lua-api.md`, `docs/scripting.md`,
`docs/mcp/guide/input.md`, `docs/hot-reload.md`.
