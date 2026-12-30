# Manual de JasperEngine (español)


---

# Capítulo 0. Introducción: qué es JasperEngine y cómo leer este manual

Este manual está escrito para alguien que **nunca ha usado el motor** (ni quizá ningún motor de
juegos). Cada capítulo explica una tarea, primero con el editor (ratón y menús) y, cuando existe,
también con comandos.

## Qué es JasperEngine

Un motor de juegos con editor. Hace juegos 2D y 3D para Windows, Linux, macOS, Android, iOS y web
(HTML5). Se programa con **Lua** (también admite C++). Usa los mismos nombres que **Unity** para el
editor y para la programación (Hierarchy, Inspector, GameObject, Prefab...). La tabla completa de
equivalencias está en `docs/unity-glossary.md`. Si ya conoces Unity, casi todo te sonará.

## Cómo está organizado este manual

| Capítulo | Para qué sirve |
|---|---|
| 1. Primeros pasos | instalar, abrir el editor, crear un proyecto y pulsar Play |
| 2. Conceptos | las piezas del motor: escena, GameObject, componente, asset, prefab |
| 3. Programar con Lua | tu primer script y el vocabulario de la programación |
| 4. Modelar | cómo conseguir y poner modelos 3D |
| 5. Texturas y materiales | imágenes, materiales, shaders |
| 6. Animar | clips, Animator, animación por poses |
| 7. Mecánicas | movimiento, física, colisiones, objetos, guardado |
| 8. Interfaz | menús y HUD con HTML/CSS |
| 9. Luz, cámara y efectos | iluminación, sombras, cámaras, post-proceso, niebla |
| 10. Sonido, idiomas y datos | audio, textos en varios idiomas, guardar partidas |
| 11. Publicar, probar y optimizar | exportar el juego y medir su rendimiento |
| 12. Estilo PlayStation 1 | cómo dar a **tu** juego el aspecto de la PS1 |

Si solo te interesa el estilo PS1, lee los capítulos 1 y 2 y salta al 12.

## Convenciones

- Los nombres de menús, ventanas y botones se dejan en **inglés**, tal como los muestra el editor
  (**File > Save**). Ver el apartado siguiente.
- Cada paso del editor viene antes que el equivalente en comandos, que está bajo **Con comandos
  (opcional)**.
- **Qué deberías ver** dice cómo comprobar que el paso salió bien.
- **Errores frecuentes** reúne los fallos probables y su arreglo.
- **Fuentes en el repositorio** nombra los archivos de documentación de donde sale lo escrito.
- **Lo que este capítulo no pudo comprobar**: este manual se redactó leyendo la documentación del
  motor, sin abrir el editor. Todo lo que dice ese apartado queda por verificar.
- Los ejemplos de código marcados "ejemplo del manual" los escribió este manual a partir de la
  documentación; los demás vienen de ella.

## Idioma: español e inglés

- **Tu juego** puede tener textos en varios idiomas: capítulo 10 (tablas de cadenas, `Localization`).
- **El editor** viene en inglés. En esta versión (la de la rama PS1) puedes cambiarlo a español en **Edit > Preferences > General > Editor Language** (`es`). Traduce los menús, los títulos de ventana y los botones principales; lo que no tiene traducción sigue en inglés (por ejemplo muchos nombres del Inspector). Por eso este manual deja los nombres en inglés y los explica.
- **La demo PS1** (`demos/ps1`) tiene español e inglés: la tecla `L` cambia el idioma y la elección se
  recuerda.
- Este manual solo existe en español por ahora.

## Herramientas para agentes (MCP)

El editor incluye un servidor MCP: una forma de controlarlo desde un programa o desde un asistente de
IA. Con la línea de comandos: `jasperengine-editor call <herramienta> ...`. Para un principiante no es
necesario. Se menciona como "Con comandos" porque es la vía que se pudo documentar con exactitud.
La lista de herramientas está en `docs/mcp/TOOLS.md`.

## Lo que este capítulo no pudo comprobar

- La opción de idioma del editor se compiló en GitHub, pero no se abrió en un Windows real.

## Fuentes en el repositorio

`docs/unity-glossary.md`, `docs/mcp/guide/README.md`, `demos/ps1/README.md`, `AGENTS.md`.

---

# Capítulo 1. Primeros pasos

Objetivo: tener el editor abierto, un proyecto creado y haber pulsado **Play** una vez.

## 1.1 Conseguir el editor

Opción A, **ya compilado para Windows** (la forma fácil): en la página del repositorio, **Releases**,
etiqueta `ps1-editor-windows-x64` (pre-release). Contiene el editor con las opciones PS1.

1. Descarga el `.zip` y descomprímelo en una carpeta con permiso de escritura (por ejemplo
   `C:\JasperEngine`). Evita rutas protegidas como `Program Files`.
2. Abre la carpeta `bin` y ejecuta `jasperengine-editor.exe`.
3. Lee el `LEEME.txt` incluido.

Opción B, **compilarlo tú** (Linux, con Docker): `tools/build.sh linux`. El editor queda en
`build/linux/editor-install/bin/jasperengine-editor` (`AGENTS.md`, sección Build).

Requisito en Windows: **Windows 10 versión 1903 o superior** (`docs/editor/text-and-languages.md`);
en una versión anterior el editor se detiene al arrancar con un mensaje.

Qué deberías ver: la ventana del editor o, si no hay proyecto reciente, el **Project Hub** (apartado
siguiente).

## 1.2 El Project Hub: crear un proyecto

El Project Hub es la pantalla de inicio. Sale al arrancar si no hay un proyecto reciente, con **File >
Project Hub...** y con **File > New Project...**.

1. Elige una plantilla:
   - **Empty**: una escena 3D `Main` con solo una cámara.
   - **3D**: escena iluminada con luz direccional con sombras, cielo, suelo de 20 x 20 m y un cubo que
     gira con `scripts/Rotator.lua`.
   - **2D**: un sprite que se mueve con las flechas o WASD, sobre un lienzo de 1280 x 720.
   - **UI**: un menú principal en HTML/CSS con botones Play y Quit.
2. Escribe **Project Name** (por defecto "New Project") y **Location** (por defecto
   `~/JasperEngine Projects`).
3. Pulsa **Create**. Está desactivado mientras la carpeta destino exista y no esté vacía.

Para un primer contacto, elige **3D**.

Con comandos (opcional): `jasperengine-editor mcp --create <carpeta-vacía>` crea un proyecto vacío.

Qué deberías ver: el editor abierto con la escena de la plantilla.

Otras entradas del Hub: **Open Folder...** abre una carpeta con `project.yaml`; **Import > From Zip...** y
**From Git URL...** traen proyectos ajenos.

## 1.3 Las ventanas del editor

Los nombres son los de Unity:

| Ventana | Qué muestra |
|---|---|
| **Hierarchy** | la lista de objetos (GameObjects) de la escena, en árbol |
| **Scene view** | la escena en 3D (o 2D) para colocar cosas |
| **Game view** | lo que verá el jugador, con la cámara del juego |
| **Inspector** | las propiedades del objeto o archivo seleccionado |
| **Project window** | las carpetas y archivos del proyecto |
| **Console** | mensajes, avisos y errores del motor y de tus scripts |

Otras ventanas están en el menú **Window** (por ejemplo **Window > Animation > Animator**).

## 1.4 Moverse por la Scene view

- Botón derecho del ratón apretado + teclas **W A S D Q E**: vuelas por la escena (la rueda cambia la
  velocidad; Shift la multiplica).
- Botón central: orbitar (con Shift, desplazar; con Ctrl, acercar). Alt + botón izquierdo también orbita.
- Rueda: acercar y alejar.
- **F** encuadra el objeto seleccionado.
- Un clic selecciona lo que hay bajo el puntero. Shift+clic añade a la selección; Ctrl+clic alterna.

## 1.5 Atajos esenciales

Todos se pueden cambiar en **Edit > Shortcuts...**. Lista completa: `docs/editor/keyboard-shortcuts.md`.

| Acción | Atajo |
|---|---|
| Guardar | Ctrl+S |
| Guardar todo | Ctrl+Shift+S |
| Abrir proyecto | Ctrl+O |
| Deshacer / Rehacer | Ctrl+Z / Ctrl+Y |
| Duplicar | Ctrl+D |
| Renombrar | F2 |
| Borrar | Delete |
| Encuadrar selección | F |
| Buscar cualquier comando | Ctrl+K (**Edit > Search All...**) |
| Play | Ctrl+P |
| Pausa | Ctrl+Shift+P |
| Build Settings | Ctrl+Shift+B |

En macOS, Ctrl es la tecla Cmd.

## 1.6 Tu primera prueba: Play

1. Con la plantilla 3D abierta, pulsa **Play** (Ctrl+P).
2. Mira la **Game view**: el cubo debe girar.
3. Pulsa Play otra vez para detener. **Lo que cambies durante Play no se guarda** (como en Unity); para
   comprobarlo, mueve algo en Play y detén: vuelve a su sitio. (Esto es la regla de Unity; la documentación
   consultada no la repite para este motor, ver el final del capítulo.)

## 1.7 Crear y guardar

1. Menú **GameObject** (o clic derecho en la **Hierarchy**) para crear objetos.
2. Selecciona el objeto, cambia valores en el **Inspector**.
3. **File > Save** (Ctrl+S) guarda la escena.
4. Todo cambio del editor se puede deshacer con Ctrl+Z. El motor escribe los archivos de forma atómica
   (`docs/data-safety.md`): un corte de luz no deja un archivo a medias.

## Errores frecuentes

| Síntoma | Causa | Solución |
|---|---|---|
| El editor se cierra al arrancar en Windows | Windows anterior a 10 1903 | actualizar Windows |
| **Create** no se activa | la carpeta ya existe y no está vacía | otro nombre u otra ubicación |
| Los cambios hechos durante Play se pierden | es lo normal | pararlo y repetir el cambio en modo edición |
| El Hub no aparece | hay un proyecto reciente | **File > Project Hub...** |
| Un proyecto reciente aparece en gris | la carpeta se movió | **Locate...** o **Remove from List** |

## Lo que este capítulo no pudo comprobar

- Que los cambios hechos en Play se descarten (regla de Unity, no confirmada en la documentación del motor).
- El aspecto exacto de las ventanas: no se abrió el editor.
- El contenido del `.zip` publicado más allá de su `LEEME.txt`.

## Fuentes en el repositorio

`docs/editor/project-hub.md`, `docs/editor/scene-view.md`, `docs/editor/keyboard-shortcuts.md`,
`docs/editor/text-and-languages.md`, `docs/data-safety.md`, `AGENTS.md`.

---

# Capítulo 2. Conceptos básicos del motor

Antes de construir nada conviene conocer las piezas. Son las mismas que en Unity.

## 2.1 Proyecto

Una carpeta con un archivo `project.yaml`. Dentro hay escenas, scripts, imágenes, modelos, sonidos...
Los ajustes del proyecto están en **Project Settings** y se guardan en `project.yaml`.

## 2.2 Escena (Scene)

Un "nivel" o pantalla: una colección de objetos. Un juego tiene varias (menú, nivel 1, ...). Hay
escenas **3D**, **2D** y **UI**. Una escena puede tener **escenas hijas** (por ejemplo una escena UI con el
HUD sobre la escena de juego).

## 2.3 GameObject

Todo lo que hay en una escena es un **GameObject**: una caja vacía con nombre, posición, rotación y
escala (su **Transform**). Lo que hace cada uno lo decide lo que le añades.

- Tiene **Active** (activo o no), **Tag** y **Layer**.
- Un GameObject puede ser hijo de otro: se mueve con su padre.
- Crear: menú **GameObject** o clic derecho en la **Hierarchy**.

## 2.4 Componente (Component)

Una pieza de comportamiento que se añade a un GameObject con **Add Component** en el Inspector. Ejemplos
que aparecen en la documentación: malla (mesh), cámara (camera), luz (light), Rigidbody (física 3D),
Rigidbody 2D, Audio Source, Animator, Animation Player, Fog, Script...

Un GameObject con malla se ve; con luz alumbra; con Rigidbody cae por la gravedad; con Script ejecuta tu
código.

## 2.5 Asset

Cualquier archivo del proyecto: imagen, modelo, sonido, script, material, escena, prefab. Se ven en la
**Project window**. Cada asset tiene un archivo `.meta` con su identificador (GUID): por eso puedes mover o
renombrar un archivo y las referencias siguen funcionando.

## 2.6 Prefab

Un GameObject (con sus hijos) guardado como plantilla en un archivo `.prefab`. Sirve para todo lo que
pones más de una vez (enemigos, monedas, puertas) o que un script crea mientras se juega.

- Cambiar una **instancia** en la escena solo cambia esa instancia (un *override*).
- **Apply** copia el cambio al prefab; **Revert** descarta los overrides.
- Para reestructurar un prefab hay que abrirlo en **Prefab Mode**.

## 2.7 Script

Un archivo Lua en la carpeta `lua` del proyecto, que se añade a un GameObject con el componente
**Script**. Capítulo 3.

## 2.8 Material, shader y textura

- **Textura**: una imagen.
- **Material**: cómo se pinta una superficie (color, textura, brillo).
- **Shader**: el programa que dibuja con ese material. El estilo PS1 es un shader (capítulo 12).

## 2.9 Física

3D con Jolt (`Rigidbody`), 2D con Box2D (`Rigidbody2D`). Son mundos separados; no se mezclan. Capítulo 7.

## 2.10 Cómo se relacionan

```
Proyecto
 └─ Escena
     └─ GameObject  (Transform)
         ├─ Componente: malla, luz, cámara, Rigidbody, ...
         └─ Componente: Script (Lua)
Assets (en disco): imágenes, modelos, sonidos, materiales, prefabs, scripts
```

## 2.11 Deshacer, copiar y arrastrar

- **Ctrl+Z** deshace casi cualquier acción del editor.
- En la **Project window**: Copiar (Ctrl+C), Cortar (Ctrl+X), Pegar (Ctrl+V), Duplicar (Ctrl+D). Un
  nombre ocupado nunca se sobrescribe: la copia se llama `hero 1.png`, `hero 2.png`.
- Arrastrar un script desde la Project window a un GameObject lo adjunta.
- Crear archivos: botón **+** de la Project window, o **Assets > Create**, o clic derecho > **Create**
  (Folder, Lua Script, HTML Document, Animation Clip, Animator Controller, Fog Profile, Procedural
  Material, Sprite Atlas...).

## Errores frecuentes

| Síntoma | Causa | Solución |
|---|---|---|
| Un objeto no se ve | le falta malla, está inactivo, o la cámara no lo enfoca | revisa **Active**, el componente de malla y la posición |
| Un cambio en una instancia no llega a las demás | es un override | **Apply** en el Inspector o editar en Prefab Mode |
| No puedes mover un hijo de un prefab | las instancias no se reestructuran | abre el prefab (Prefab Mode) |
| Dos objetos no chocan | falta collider en alguno | capítulo 7 |

## Lo que este capítulo no pudo comprobar

- La lista exacta de componentes del menú **Add Component**: se nombran solo los que aparecen en la
  documentación.

## Fuentes en el repositorio

`docs/unity-glossary.md`, `docs/editor/project-window.md`, `docs/mcp/guide/prefabs.md`,
`docs/mcp/guide/physics.md`, `docs/scripting.md`.

---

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

---

# Capítulo 4. Modelar: conseguir y usar modelos 3D

**JasperEngine no es un programa de modelado.** No tiene herramientas para esculpir ni editar polígonos.
Los modelos se crean en otro programa y se importan. Este capítulo explica cómo.

## 4.1 Formatos que acepta

- `.gltf` y `.glb` (el recomendado).
- `.fbx` (el editor lo convierte a `.glb`).
- `.obj`.

(`docs/model-loading.md`, `docs/meshes.md`.)

## 4.2 Dónde modelar

Cualquier programa que exporte a glTF/GLB. Blender es gratuito y exporta glTF directamente. Este manual
no incluye tutoriales de Blender: busca "Blender low poly tutorial" para aprender a modelar.

Reglas básicas que facilitan la importación:

1. **Pies en el origen** y el personaje mirando hacia delante.
2. **Escala real**: 1 unidad = 1 metro. Una persona mide unos 1,8.
3. **Desplegado UV** (cada vértice con coordenadas de textura). Sin UV la textura no se aplica.
4. **Pocos triángulos** (ver el capítulo 12 para cifras de la época PS1).
5. Aplica transformaciones antes de exportar (escala 1, rotación 0).

## 4.3 Importar un modelo al proyecto

1. Copia el `.glb` a la carpeta del proyecto, o arrástralo a la **Project window**.
2. Espera a que el distintivo (badge) del modelo pase de *queued/cooking* a *cooked*: el editor lo
   procesa en segundo plano y la barra de estado lo indica.
3. Arrastra el modelo a la **Scene view** o a la **Hierarchy**. Se crea un GameObject con sus piezas.

Con comandos (opcional): `import_files` copia archivos al proyecto (la documentación lo nombra para
copiar archivos `.ies`).

Qué deberías ver: el modelo en la escena, con el tamaño que tenía al exportar.

## 4.4 Ajustes de importación

Cada modelo tiene un archivo `.meta` con sus ajustes (`import.modelImporter`). Los valores por defecto
están en **Project Settings > Mesh**, por plataforma. El editor "cocina" cada modelo: reescribe su
geometría con meshoptimizer para que ocupe menos y cargue antes. El original nunca se modifica.

- **Project Settings > Mesh > Cache Size** limita la caché; **Clear Mesh Cache** la vacía.
- Al exportar, cada plataforma recibe su versión cocinada.

## 4.5 Mallas básicas sin salir del editor

Con **GameObject** puedes crear primitivas (cubo, esfera...). La documentación consultada no lista las
primitivas exactas; el menú real las muestra. Sirven para maquetar un nivel antes de tener modelos.

## 4.6 Colliders y escala

Un modelo no choca por sí solo. Necesita un Rigidbody con collider (capítulo 7). Los tamaños del collider
están en unidades locales de la malla y se multiplican por la escala del objeto: no los corrijas a mano.

## 4.7 Niveles de detalle (LOD)

El motor puede usar versiones más sencillas del modelo según la distancia (`docs/lod.md`). Para empezar
no es necesario.

## 4.8 Voxels y terreno

Si prefieres un mundo de bloques o un paisaje, el motor tiene herramientas propias: `docs/voxels.md` y
`docs/terrain.md`. Quedan fuera de este manual por su extensión.

## Errores frecuentes

| Síntoma | Causa | Solución |
|---|---|---|
| El modelo sale enorme o diminuto | escala distinta al exportar | exportar a 1 unidad = 1 m |
| Sin textura | falta UV o material | desplegar UV; asignar material (capítulo 5) |
| El modelo aparece de lado | ejes distintos | corregir al exportar |
| Tarda en verse "cocinado" | se procesa en segundo plano | esperar al distintivo *cooked* |

## Lo que este capítulo no pudo comprobar

- Las primitivas disponibles en el menú **GameObject**.
- Cómo arrastrar modelos exactamente (se asume el mismo gesto que en Unity).
- Los ajustes concretos de **Project Settings > Mesh**.

## Fuentes en el repositorio

`docs/model-loading.md`, `docs/meshes.md`, `docs/lod.md`, `docs/mcp/guide/meshes.md`,
`docs/mcp/guide/physics.md`.

---

# Capítulo 5. Texturas, materiales y shaders

## 5.1 Conceptos

- **Textura**: una imagen que se pega sobre un modelo.
- **Material**: guarda cómo se pinta una superficie: color, textura, brillo, metal, transparencia.
- **Shader**: el programa de dibujo que usa el material. Sin elegir ninguno se usa el shader normal
  ("Lit", con iluminación realista).

## 5.2 Formatos de imagen

png, jpg, tga, bmp, gif, psd, hdr, tif/tiff, exr (solo en el editor), svg y ktx2 (`docs/textures.md`).
Para pixel art y para el estilo PS1 se usa **png**.

## 5.3 Importar una imagen

1. Copia el archivo a la carpeta del proyecto o arrástralo a la **Project window**.
2. Al seleccionarla, el Inspector muestra sus ajustes de importación (se guardan en el `.meta`, sección
   `import.textureImporter`).
3. El editor la "cocina" por plataforma: la convierte a un formato comprimido (KTX2) con su cadena de
   mipmaps. La original no cambia.

Ajustes que menciona la documentación: tipo de textura, canal de alfa, volteo del canal verde (mapas de
normales), **Max Size**. La lista completa y sus nombres exactos están en `docs/textures.md`.

## 5.4 Crear y asignar un material

1. En la Project window: **Assets > Create** (la lista de la ventana no incluye "Material" entre sus
   entradas; los materiales también se crean desde el componente de malla). Un objeto con malla
   tiene un material por cada "submalla" (submesh).
2. Selecciona el objeto, abre el componente de malla en el Inspector y edita el material de la submalla:
   color base, textura, metal, rugosidad.
3. Con comandos (opcional): `create_material path="materials/rojo.material" values={...}` y
   `set_properties entity="Coche" values={"mesh": {"submeshes[0].material.shader": "library:ps1"}}`
   (el primero es de `docs/mcp/guide/materials.md`; el segundo es el que usa la demo PS1).

Qué deberías ver: la superficie cambia de aspecto en la Scene view y la Game view.

## 5.5 Materiales realistas (PBR)

El shader normal admite capas opcionales: **clearcoat** (barniz), **sheen** (tela), **anisotropy**
(metal cepillado), **iridescence**, **transmission** (vidrio), **volume**, **specular** y **hex** (rompe
la repetición visible de una textura). Cada una se enciende con `enabled` y no cuesta nada mientras está
apagada (`docs/mcp/guide/materials.md`). Para empezar basta con color, textura, metal y rugosidad.

## 5.6 Pintar texturas

El motor no es un programa de dibujo. Opciones:

- Pixel art: Aseprite (el motor lee `.aseprite`, `docs/aseprite.md`) o Piskel/LibreSprite.
- Foto o ilustración: GIMP, Krita, Photoshop (el motor lee `.psd`).
- Texturas generadas: el motor trae un editor de **materiales procedurales** (**Assets > Create >
  Procedural Material**; `docs/editor/procedural-material.md`) y herramientas de síntesis
  (`docs/mcp/guide/texture-synthesis.md`).
- Paletas: `docs/palettes.md`.

Para texturas de estilo antiguo (PS1): tamaño 64, 128 o 256 píxeles, pocos colores, luz pintada.
Detalle en el capítulo 12, apartado 8.

## 5.7 Shaders incluidos

Los shaders de la biblioteca se eligen con **Shader** en el material y se escriben como
`library:<nombre>`. Los de estilo PS1 son `library:ps1` y `library:ps1_screen`. La lista completa se genera en
`docs/shaders/library.md` con `jasperengine-editor shaders --library all --doc docs/shaders/library.md`.

## 5.8 Escribir tu propio shader

Los shaders se escriben en GLSL con una cabecera de manifiesto (`@shader`, `@property`, `@feature`,
`@state`) y viven en `engine/shaderlib` (los de la biblioteca) o en tu proyecto. Debe funcionar en
las cinco APIs gráficas del motor sin shaders de cómputo. Es un tema avanzado: léelo en
`docs/mcp/guide/shaders.md` y copia como modelo `engine/shaderlib/library/ps1.frag`.

## Errores frecuentes

| Síntoma | Causa | Solución |
|---|---|---|
| La textura sale negra | modelo sin UV, o ruta mal puesta | revisar UV y el campo de textura |
| Se ve borrosa | filtro suave y mipmaps | para pixel art, importar sin filtrado o usar `library:ps1` |
| La transparencia no recorta | el material no usa alfa | usar un shader con recorte (en PS1: opción `CUTOUT`) |
| Un cambio de material no se ve | cambiaste otro submesh | `submeshes[N]` es una por submalla |

## Lo que este capítulo no pudo comprobar

- Dónde está exactamente el comando para crear un material en el menú del editor (la documentación
  lo hace con el Inspector de la malla o con comandos).
- Los nombres de los ajustes de importación de texturas en el Inspector real.

## Fuentes en el repositorio

`docs/textures.md`, `docs/mcp/guide/textures.md`, `docs/mcp/guide/materials.md`,
`docs/mcp/guide/shaders.md`, `docs/editor/procedural-material.md`, `docs/aseprite.md`,
`docs/palettes.md`, `docs/shaders/ps1.es.md`.

---

# Capítulo 6. Animar

El motor ofrece cuatro formas de animar. Elige según el caso.

| Quiero... | Usar |
|---|---|
| Mover una puerta, un panel, una luz con fotogramas clave | **Animation Clip** (`.anim`) + **Animation Player** |
| Un personaje con estados (quieto, andar, saltar) que cambian por reglas | **Animator** (máquina de estados) |
| Un humanoide con poses clave y transiciones elásticas | **Pose Animation** (`.poseanim`) |
| Animar vértices (banderas, agua, cuerpos blandos) | **Vertex Animation** (`docs/vertex-animation.md`) |

## 6.1 Animation Clip, paso a paso

1. Abre **Window > Animation > Animation** (Ctrl+6) y selecciona el objeto que quieres animar.
2. Si no tiene Animation Player, la ventana dice "To begin animating *Nombre*, create an Animation Clip." y
   muestra **Create...**. Pulsa, elige dónde guardar el `.anim`. Se añade un Animation Player con el clip.
3. **+ Add Property** abre un árbol con lo animable: Position, Rotation, Scale de cualquier hijo, Blend
   Shapes, y las propiedades de cada componente (color de una luz, activo/inactivo, valores de tus
   scripts...). Cada propiedad añadida recibe una clave en la posición del cursor.
4. Para poner claves hay dos formas:
   - **Record** (círculo rojo o tecla `R`): la línea de tiempo se pone roja y, al mover el objeto o sus
     hijos con las herramientas de la Scene view, se crea una clave en el fotograma más cercano.
   - Editar los valores en el Inspector con el cursor en otro fotograma.
5. Dale a la reproducción para previsualizar.
6. Para reproducirlo en el juego: el Animation Player lista los clips; en Lua `anim:play()` o
   `self.player:play("Walk")` según la documentación (`docs/mcp/guide/lua-api.md`).

Los clips también se crean con **Assets > Create > Animation Clip** y se arrastran sobre un objeto.

Los clips de modelos glTF/FBX (`models/hero.gltf#Walk`) se usan como clips de solo lectura y se pueden
extraer a `.anim` editables.

Qué deberías ver: el objeto moviéndose entre las claves al previsualizar y en Play.

## 6.2 Animator (máquina de estados)

1. **Assets > Create > Animator Controller**. Doble clic: se abre en **Window > Animation > Animator**.
2. Selecciona al personaje y **Add Component > Animation > Animator**; asigna el controlador.
3. En el controlador se crean estados (cada uno con un clip) y transiciones con condiciones sobre
   **parámetros** (float, int, bool, trigger).
4. Desde Lua se cambian los parámetros con `setFloat`, `setBool`, `setTrigger` (los nombra la
   documentación del Animator).

Atajo: el botón **New from Player** del Animator crea un controlador con un estado por clip de un
Animation Player.

Admite capas, máscaras de avatar, mezclas (blend trees), montajes, IK y movimiento raíz.

## 6.3 Pose Animation (humanoides)

1. **Window > Animation > Pose Animation**.
2. Selecciona un modelo humanoide y pulsa **Use Selection**. La etiqueta `Humanoid 22/22` indica que se
   encontraron todas las partes; si falta alguna, **Map Bones...**.
3. **New** crea un `.poseanim` junto al modelo con una pose neutra; añade poses clave.
4. Elige el **feel** (snappy, cartoon, rubbery, heavy, stop-motion...) y **humanize**.
5. Se reproduce con el componente **Pose Animator**, o se convierte a un clip `.anim`.

Sirve para cualquier humanoide, sin retargeting.

## 6.4 Animación estilo PS1

La consola animaba muñecos de piezas rígidas (cada miembro giraba en su articulación) o, en algún
juego, vértices. En JasperEngine: animación por huesos o por piezas con **Animation Clip**, a pocos
fotogramas por segundo, o **Pose Animation** con el feel `stop-motion`. Detalle en el capítulo 12.

## Errores frecuentes

| Síntoma | Causa | Solución |
|---|---|---|
| La ventana no deja animar | el objeto no está seleccionado | seleccionarlo |
| Al grabar no se crea clave | no está activo **Record** | pulsar el círculo rojo o `R` |
| El clip no se mueve en Play | falta Animation Player o clip sin reproducir | añadir el componente y llamar a `play` |
| Un humanoide no se mapea | huesos con nombres raros | **Map Bones...** |

## Lo que este capítulo no pudo comprobar

- Los métodos Lua exactos del Animator y del Animation Player (consultar `lua-api.md`).
- Los pasos para crear estados y transiciones en la ventana del Animator.

## Fuentes en el repositorio

`docs/animation-clips.md`, `docs/animator.md`, `docs/pose-animation.md`,
`docs/vertex-animation.md`, `docs/mcp/guide/animation.md`.

---

# Capítulo 7. Mecánicas de juego

Aquí se combinan componentes y scripts para que el juego haga cosas: moverse, chocar, recoger, morir,
guardar.

## 7.1 Física: cuerpos y colliders

- 3D: **Rigidbody** (motor Jolt). 2D: **Rigidbody 2D** (Box2D). No se mezclan.
- Un *collider* es una entrada de la lista `colliders` del cuerpo, no un componente aparte.
- Un cuerpo sin ningún collider no choca.
- Tipo de cuerpo:
  - **dynamic**: lo mueve la física (personaje, cajas).
  - **static**: suelos y escenario, no se mueve.
  - **kinematic**: lo mueves tú con script y empuja a los demás.
- Un personaje dinámico necesita un collider estático bajo sus pies.
- No adivines tamaños: deja que el collider se ajuste a la malla.

Con comandos (opcional): `edit_colliders` crea el cuerpo y su collider en el mismo objeto
(`body_type` y `add`).

## 7.2 Mover un personaje

Con física, se cambia su velocidad. Con el patrón de la documentación para 2D:

```lua
-- ejemplo del manual (propiedades de lua-api.md: linearVelocity del Rigidbody2D)
function Jugador:onUpdate()
    local x = 0
    if Input.isKeyPressed(Input.KEY_RIGHT) then x = x + 1 end
    if Input.isKeyPressed(Input.KEY_LEFT)  then x = x - 1 end
    self.body.linearVelocity = Vector2(x * self.velocidad, self.body.linearVelocity.y)
end
```

`self.body` sería un `Rigidbody2D(self.scene, self.entity)` creado en `init`. En 3D existe
`linearVelocity` como `Vector3` (`setLinearVelocityXYZ(x, y, z)` evita crear objetos cada fotograma).
Cambia las velocidades en `onFixedUpdate` si quieres que dependan del paso fijo de la física.

Sin física (movimiento "a mano"): cambiar `go.position` como en el capítulo 3.

## 7.3 Detectar choques

Define estos métodos en el script del objeto:

| Método | Cuándo |
|---|---|
| `onCollisionEnter(self, collision)` / `Stay` / `Exit` | tocar otro cuerpo (3D) |
| `onTriggerEnter(self, other)` / `Stay` / `Exit` | entrar en una zona sin chocar (3D) |
| `onCollisionEnter2D`, `onTriggerEnter2D`... | lo mismo en 2D |

Un *trigger* es un collider que no bloquea: sirve para monedas, zonas de meta, puertas.

## 7.4 Recoger objetos y enemigos con prefabs

1. Haz la moneda (o el enemigo) como GameObject con collider en modo trigger.
2. Conviértela en prefab (capítulo 2).
3. Colócala varias veces en la escena arrastrando el prefab, o créala por script con
   `GameObject.instantiate`.
4. En su script, en `onTriggerEnter`, suma puntos y destruye el objeto.

## 7.5 Estados del juego

Un patrón sencillo: una tabla con el estado (`"menu"`, `"jugando"`, `"fin"`) y comprobarla en `onUpdate`.
Para cambiar de nivel, `SceneManager.loadScene`. Para que un objeto sobreviva al cambio,
`DontDestroyOnLoad`.

## 7.6 Mecánicas ya hechas

El motor incluye sistemas listos que conviene conocer:

- **Diálogos** con ramas y variables: `docs/dialogue.md`, **Window > Dialogue**.
- **Navegación** (NavMesh, agentes que buscan camino): `docs/mcp/guide/navigation.md`, **Window > AI >
  Navigation**.
- **Tilemaps** para niveles 2D: `docs/tilemaps.md`.
- **Partículas**: `docs/particles-pixel.md`, **Window > Visual Effects > Particle Effect**.
- **Red** (multijugador): `docs/mcp/guide/networking.md`.
- **Cámara**: seguimiento y sacudida, capítulo 9.

## 7.7 Guardar la partida

`SaveGame.write("slot1", datos)` y `SaveGame.read("slot1")`. Detalle en el capítulo 10.

## 7.8 Probar sin jugar a mano

El motor puede grabar entradas y reproducirlas (`docs/input-recording.md`) y tiene pruebas de juego
(`docs/game-tests.md`). Útil cuando el juego crece.

## Errores frecuentes

| Síntoma | Causa | Solución |
|---|---|---|
| El personaje atraviesa el suelo | falta collider estático | añadirlo |
| El trigger no se activa | uno de los dos no tiene cuerpo, o el trigger no está marcado | revisar ambos |
| Se mezcla 2D con 3D y nada choca | son mundos distintos | usar solo uno |
| El collider no encaja | tamaño puesto a mano | volver a ajustarlo a la malla |
| El método de colisión no se llama | falta el collider o el nombre está mal escrito | revisar el nombre exacto |

## Lo que este capítulo no pudo comprobar

- El ejemplo de movimiento 2D no se ejecutó.
- Cómo marcar un collider como trigger en el Inspector (el campo exacto).
- `GameObject.destroy` con el objeto de un trigger: ver `lua-api.md`.

## Fuentes en el repositorio

`docs/mcp/guide/physics.md`, `docs/mcp/guide/lua-api.md`, `docs/mcp/guide/prefabs.md`,
`docs/dialogue.md`, `docs/tilemaps.md`, `docs/input-recording.md`, `docs/game-tests.md`.

---

# Capítulo 8. Interfaz: menús y HUD

Hay dos sistemas.

| Sistema | Cuándo |
|---|---|
| **HTML/CSS (UI Document)** | menús, HUD, inventarios, ajustes, tiendas, pantallas de carga: todo con diseño |
| **UI de componentes** (Image, Text, Button, Panel...) | unos pocos elementos colocados en píxeles |

La recomendación de la documentación: HTML/CSS para casi todo.

## 8.1 UI con HTML y CSS

Se escribe como una página web normal (HTML5 y CSS) y la lógica va en **Lua** en vez de JavaScript. El
motor la dibuja sin navegador y la recarga al guardar.

1. En la Project window: **Create > HTML Document**. Crea `menu.html` (y su CSS).
2. Edita el HTML:

```html
<!-- ejemplo del manual -->
<div class="menu">
  <h1>Mi juego</h1>
  <button id="jugar">Jugar</button>
  <button id="salir">Salir</button>
</div>
```

3. Un objeto con el componente **UI Document** muestra un `.html`. Crea uno con la herramienta
   `create_ui_document`, o crea un objeto de tipo `ui_document` y ponle `filename`. Un documento por
   GameObject.
4. Los scripts del documento se enlazan en Lua; el modo edición no ejecuta Lua, solo Play.
5. `docs/mcp/guide/html-ui-examples/` y `.jasperengine/engine-api/html-ui-examples/` traen ejemplos
   completos para copiar. La plantilla **UI** ya contiene un menú así.

Reglas:

- **1 `px` de CSS es 1 píxel del lienzo** del proyecto. `100vw` x `100vh` es el lienzo entero.
- El documento se dibuja sobre la cámara, delante de la UI de componentes.
- **Render Mode** (ajuste de la escena `html_ui_render_mode`): `overlay` (por defecto, sin efectos de
  post-proceso, texto nítido) o `camera` (pasa por el post-proceso, por ejemplo CRT o VHS).
- No todo CSS está soportado; el motor avisa de lo que no dibuja con archivo, línea y código. La lista
  generada está en `docs/mcp/guide/html-ui-support.md`.

## 8.2 UI de componentes

Con el menú **GameObject > UI** (o `create_ui`): Text, Image, Button, Panel, Scrollbar, Progressbar,
InputField, grupos de diseño. Opciones útiles:

- **Canvas Group**: alfa, interactuable, bloquear clics para ocultar o desactivar un panel entero.
- **Canvas Scaler**: escala la interfaz según el tamaño de la pantalla.
- Un clic de botón es el evento `onClick`.

## 8.3 Un HUD que no se pierda en el mundo 3D

Los componentes de interfaz en una escena 3D viven **en el mundo**. Para un HUD fijo en pantalla:

1. Crea una escena de tipo **UI**.
2. Enlázala a la escena de juego como **escena hija** (en la demo: `create_scene` con `type: "UI"` y
   `set_child_scene`; en Lua, `Engine.addSceneLayer` o `SceneManager.addChildScene`).
3. Las escenas de capas y UI **no pasan** por el post-proceso (por ejemplo `library:ps1_screen`), así que el
   HUD queda nítido.

## 8.4 Fuentes y texto

- Fuentes de píxel: `builtin:pixel` y las de `docs/pixel-fonts.md`.
- El texto admite cualquier idioma y emoji (`docs/editor/text-and-languages.md`).
- Textos en varios idiomas: capítulo 10.

## 8.5 Pantallas pequeñas y móviles

`docs/mcp/guide/safe-area.md` explica las zonas seguras (muescas y esquinas redondeadas).

## 8.6 Texto con efectos

Hay efectos de texto (`text-effect`) y partículas dentro de la UI (`docs/mcp/guide/ui.md`,
`html-ui-effects.md`, `title-art.md`).

## Errores frecuentes

| Síntoma | Causa | Solución |
|---|---|---|
| El documento no se ve en la Scene view | se ve en la Game view | mirar la Game view |
| La lógica no funciona en modo edición | el edit mode no corre Lua | probar con Play |
| El HUD se mueve con la cámara 3D | está en la escena 3D | ponerlo en una escena UI hija |
| Una propiedad CSS no hace nada | no está soportada | ver `html-ui-support.md` |
| El HUD sale con el efecto CRT | Render Mode `camera` | usar `overlay` |

## Lo que este capítulo no pudo comprobar

- Los pasos del editor para crear un UI Document sin comandos.
- La API Lua exacta para conectar botones de un documento (ver los ejemplos en
  `html-ui-examples`).

## Fuentes en el repositorio

`docs/mcp/guide/html-ui.md`, `docs/mcp/guide/html-ui-support.md`, `docs/mcp/guide/ui.md`,
`docs/editor/project-hub.md`, `docs/pixel-fonts.md`, `docs/mcp/guide/safe-area.md`.

---

# Capítulo 9. Luz, cámara y efectos

## 9.1 Luces

Un GameObject con el componente **Light**. Tipos: direccional (el sol), de punto, foco (spot) y de área
(panel suave). La luz direccional apunta según su rotación; por defecto la dirección local es hacia
abajo, `[0, -1, 0]`.

- Para sombras, activa `shadows` en la luz principal (`docs/mcp/guide/lighting.md`).
- **Light Mode** (`graphics.light_mode` en Project Settings): automático, por objeto, o en teselas
  (tiled). Automático usa teselas desde el nivel de calidad Medium y por objeto en Low.
- Sombras de contacto, sombras de cápsula para personajes, perfiles IES y luces de área están
  descritos en `docs/mcp/guide/lighting.md` y `docs/rendering/lighting.md`.
- Luz precalculada ("baked"): `docs/baked-lighting.md`.

Qué deberías ver: el objeto iluminado y sombreado según el ángulo de la luz.

## 9.2 Cielo, fondo y ambiente

Los ajustes de escena (Inspector sin nada seleccionado) incluyen color de fondo, color e intensidad de la
iluminación global (el ambiente), el cielo (Skybox) y más. Con comandos: `set_scene_settings`.

## 9.3 Niebla

Un objeto con el componente **Fog**. Tipos mencionados en la documentación: lineal, exponencial y
**Height** (niebla de altura, con opción volumétrica). Campos de Lua: `type`, `color`, `density`,
`linearStart`, `linearEnd`. **Fog Profiles** son activos que varias nieblas comparten, y **Fog Zones**
cambian el aspecto al acercarse la cámara (una cueva). `docs/mcp/guide/atmosphere.md`.

## 9.4 Cámaras

Un GameObject con **Camera**. Una cámara de perspectiva exige `0 < Near < Far`.

- **Camera Follow**: sigue a un objeto. **Camera Shaker**: sacudida (`Add Component > Rendering > Camera
  Shaker`); desde un script, `CameraShake.shake("explosion")`.
- **Cámara ortográfica** (2D): *Auto Resize* o *Size*.
- Cámaras fijas, de raíl y de persecución: `demos/ps1/lua/ps1cam.lua` es un ejemplo completo en Lua
  (capítulo 12).
- La Game view admite varios formatos (16:9, 4:3...): `configure_game_view`.

## 9.5 Post-proceso

Procesa la imagen final de la cámara principal. Es un ajuste de escena `post_processing` (Inspector sin
nada seleccionado, **Post-processing**, o `set_scene_settings`). Efectos de la documentación: exposición,
tone mapping (`none`, `aces`, `neutral`, `reinhard`, `agx`), corrección de color, viñeta, FXAA, aberración
cromática, pixelado, CRT, detección de bordes, grano de película, nitidez, VHS, bloom, desenfoque,
halación, profundidad de campo.

**Coste**: todos empiezan apagados y no cuestan nada mientras lo estén. Los de nivel T0 no añaden
pasadas; los T1 comparten una pasada; los T2 (bloom, desenfoque, profundidad de campo) añaden varias; los
`post_process` personalizados (T3) añaden una pasada cada uno. Pensando en móvil y web, enciende solo lo que
se vea.

Las cámaras secundarias, las escenas de capas y las escenas UI no se post-procesan. La Game view siempre
muestra el efecto; la Scene view solo con el botón de la varita junto a **Gizmos**.

## 9.6 Partículas y efectos visuales

- **Window > Visual Effects > Particle Effect** y **Visual Effect Designer**.
- Efectos de píxel: `docs/pixel-fx.md`.
- Líneas y estelas: `docs/mcp/guide/lines-trails.md`.

## Errores frecuentes

| Síntoma | Causa | Solución |
|---|---|---|
| No hay sombras | la luz no tiene `shadows` activado, o apunta hacia arriba | activarlo y revisar la dirección |
| Un efecto no se ve en la Scene view | se ve solo en la Game view | mirar la Game view o activar el botón de post FX |
| La niebla corta con una línea | color distinto al fondo o `far` de la cámara corto | igualar color y alargar `far` |
| El juego va lento con efectos | demasiados pases | apagar los de nivel T2 y T3 |

## Lo que este capítulo no pudo comprobar

- Los nombres de los tipos de Fog que muestra el Inspector (la documentación usa `linear` y `Height`).
- La ubicación de **Light** en **Add Component**.

## Fuentes en el repositorio

`docs/mcp/guide/lighting.md`, `docs/mcp/guide/atmosphere.md`, `docs/mcp/guide/post-processing.md`,
`docs/camera.md`, `docs/mcp/guide/camera.md`, `docs/baked-lighting.md`, `demos/ps1/lua/ps1cam.lua`.

---

# Capítulo 10. Sonido, idiomas y datos guardados

## 10.1 Sonido

- Un GameObject con **Audio Source** reproduce un clip.
- Todo sonido pasa por un **grupo del mezclador** (una "bus" con volumen en dB, silencio, solo y hasta 8
  efectos) dentro de un árbol bajo **Master**. El proyecto tiene un activo **Audio Mixer** (`.mixer`)
  elegido en **Project Settings > Audio**. Un proyecto creado con este editor empieza con
  `audio/Main.mixer`.
- Los scripts cambian el mezclador con **parámetros expuestos**, `AudioMixer.setFloat("MusicVolume", -80)`,
  y con **snapshots**, `AudioMixer.transitionTo("Gameplay", 0.65)`.
- Los clips de música de 1 MiB o más se reproducen en streaming automáticamente.
- Formatos: WAV, OGG, MP3, FLAC.
- Crear un mezclador: **Create > Audio Mixer** en la Project window.

Pasos mínimos:

1. Copia el sonido al proyecto.
2. Crea un GameObject y añade **Audio Source** con el clip.
3. Para dirigirlo a un grupo, elige su **Output** (en comandos: `outputGroup: "Music"`).
4. Pulsa Play y escucha.

El motor mide los sonidos (volumen, picos, silencios, bucles) con `analyze_audio`; sirve para
revisar sin oído (`docs/mcp/guide/sound.md`).

## 10.2 Idiomas dentro de tu juego

Hay tablas de cadenas:

1. **Create > Localization > String Table** en la Project window: crea `Nombre.stringtable` con un
   espacio de nombres (el nombre del archivo), un idioma de origen y entradas `{key, text, context,
   max_chars}`.
2. Cada traducción es `Nombre.<idioma>.translation` junto a ella (estado `translated` o `needs_review`).
3. Una clave global es `<espacio>.<clave>` (`ui.menu.play`). Una clave sin espacio usa la **Default Table**
   (Project Settings > Localization).
4. En Lua:

```lua
-- de docs/localization.md
local etiqueta = Localization.get("menu.play")
Localization.setLanguage("es")   -- recordado con Remember Language Choice; "" = el del dispositivo
```

5. Los textos usan formato ICU: `{nombre}`, `{n, number}`, plurales con `{n, plural, one {# moneda}
   other {# monedas}}` y selecciones con `select`. Las reglas de plural vienen de CLDR 49.
6. Hay HTML UI y Text con claves, captura de textos que faltan y pseudo-idiomas para pruebas.

**Atención**: si cambias el texto de origen, las traducciones pasan a `needs_review` pero se siguen
mostrando.

Para algo pequeño, una tabla de Lua también sirve: `demos/ps1/lua/common.lua` guarda
`TEXT = { es = {...}, en = {...} }` y la tecla `L` cambia el idioma.

## 10.3 El idioma del editor

**Edit > Preferences > General > Editor Language**: `en` (inglés, por defecto) o `es` (español). Traduce menús, ventanas y botones principales; el resto sigue en inglés. Se guarda en los ajustes del editor. En macOS la barra de menús es nativa y queda en inglés.

## 10.4 Ajustes pequeños: PlayerPrefs

`PlayerPrefs.getInt/setInt/getString/setString(clave, valor)` y `PlayerPrefs.save()` tras un cambio
importante. Úsalo para volumen, idioma, última pestaña. Una tabla se guarda con `Json.encode`.

## 10.5 Partidas guardadas: SaveGame

Una **ranura** (slot) tiene un nombre de 1 a 48 caracteres `a-z`, `0-9`, `_`, `-` en minúsculas.

```lua
-- de docs/saved-data.md
local ok, err = SaveGame.write("slot1", {level = "forest", gold = 120},
    {meta = {title = "Bosque - 2h 13m"}})
local datos, info = SaveGame.read("slot1")
if datos then
    self.oro = datos.gold
else
    Log.warn(info.code .. ": " .. info.message)
end
```

Reglas importantes:

- Se guardan booleanos, números, textos, tablas, `Vector2/3/4` y `Quaternion`. **No** funciones, ni ciclos
  ni más de 64 niveles de anidación.
- Una ranura admite hasta 64 espacios de nombres: `SaveGame.write("slot1", inventario, {namespace =
  "inventory"})` guarda el inventario sin pisar lo demás.
- Las escrituras ocurren fuera del hilo principal; `onComplete(ok, err)` avisa al terminar.
- Se conservan varias generaciones con suma de comprobación y se recupera la última válida.
- `SaveGame.version` y `SaveGame.addMigration(n, fn)` permiten actualizar partidas viejas cuando cambias
  el formato.
- Ver las partidas en el editor: **Window > General > Saved Data**.

## Errores frecuentes

| Síntoma | Causa | Solución |
|---|---|---|
| Nombre de ranura rechazado | mayúsculas, espacios | `slot-1` |
| `encode` al guardar | hay una función o un ciclo en los datos | guardar solo datos |
| Falta una traducción | clave inexistente | en una versión de lanzamiento sale vacío, en el editor `⟦clave⟧` |
| La música no baja al llevar el volumen a -80 | el parámetro no está expuesto | exponerlo en el mezclador |

## Lo que este capítulo no pudo comprobar

- El orden de los menús del editor para crear tablas de cadenas y mezclador (salen de la documentación).
- Que `Localization.setLanguage("es")` use ese código exacto en tu tabla.

## Fuentes en el repositorio

`docs/mcp/guide/audio.md`, `docs/mcp/guide/sound.md`, `docs/localization.md`,
`docs/mcp/guide/localization.md`, `docs/saved-data.md`, `docs/mcp/guide/lua-api.md`,
`demos/ps1/lua/common.lua`.

---

# Capítulo 11. Publicar, probar y optimizar

## 11.1 Plataformas de destino

Un juego puede publicarse en Windows, Linux, macOS, Android, iOS y web (HTML5). En **Project Settings >
Player > Publishing Settings** marcas las **Target Platforms** (al menos una). Cualquier plataforma se
puede compilar igualmente.

## 11.2 Exportar el juego

1. **File > Build Settings** (Ctrl+Shift+B).
2. Elige la plataforma. Si no es destino, el editor lo avisa y ofrece **Add to Target Platforms**.
3. **Build Method**: el motor decide solo (**Auto**) entre:
   - **Prebuilt player**: no necesita compilador; el editor cocina las escenas y las junta con un
     ejecutable ya hecho. Tarda segundos.
   - **Compile from source**: compila el motor con el juego. Hace falta si el proyecto tiene scripts de
     C++, un `ProjectBuild.cmake` o plugins nativos que el jugador precompilado no admite.
4. Pulsa **Build**.
5. La carpeta resultante es el juego: se puede comprimir y repartir.

Con comandos (opcional): `jasperengine-editor build` o `build_project`.

Qué deberías ver: una carpeta con el ejecutable del juego y sus contenidos cocinados (`game.json`,
`content-manifest.json`).

## 11.3 Probar bien

- **Play** en el editor para lo cotidiano.
- Antes de publicar, **exporta y abre el juego exportado**: lo exportado es lo que usan tus jugadores.
- Prueba en el dispositivo más modesto al que vayas a llegar (móvil, navegador).
- Usa **Window > General > Recorder** para grabar la Game view a imágenes o vídeo.
- Pruebas automáticas y grabación de entradas: `docs/game-tests.md`, `docs/input-recording.md`.
- Las pruebas del motor mismo y su organización están en `docs/testing.md` (para quien contribuye al
  motor, no para hacer un juego).

## 11.4 Medir el rendimiento

**Window > Analysis > Profiler** (Ctrl+7, o clic en los FPS de la barra de estado):

1. Pulsa **Record**.
2. Juega unos segundos y revisa **CPU Usage** (Rendering, Scripts, Physics, Animation, UI...), **GPU
   Usage**, **Rendering** (llamadas de dibujo) y **GPU Memory**.
3. El presupuesto (30, 60, 90, 120, 144 o 240 fps) dibuja una línea.
4. **Pause on frame > X ms** se detiene en el primer fotograma lento.
5. **Deep Profile Lua** añade una medida por función de Lua.

## 11.5 Reducir coste (móvil y web primero)

- Apaga los efectos de post-proceso que no se noten (cada pase personalizado es una pasada de pantalla).
- Usa `render_scale` por debajo de 1 o la resolución dinámica en equipos modestos.
- Pocos polígonos y texturas pequeñas (el estilo PS1 ya lo es de por sí).
- Prefiere un solo `Sprite Batch` para muchas copias de un sprite en vez de un GameObject cada una.
- Niveles de calidad por dispositivo: `docs/device-tiers.md`.
- Un efecto desactivado no cuesta nada: es la regla del motor.

## 11.6 Informe de la exportación

**Window > Analysis > Build Report** compara dos exportaciones y muestra qué ocupa espacio; en **Project
Settings > Player** se pueden fijar presupuestos de tamaño.

## 11.7 Versiones y copias

**Window > Version Control** y `docs/editor/version-control.md` (Git, con LFS para archivos grandes). Haz
copias de la carpeta del proyecto antes de cambios grandes. Los archivos se escriben de forma atómica
(`docs/data-safety.md`).

## 11.8 Publicar

`docs/shipping.md` explica cómo una exportación pasa a ser una versión (releases) con licencias de los
componentes incluidos (`licenses/`). Para la tienda de cada plataforma sigue las reglas de esa tienda
(esta documentación no las cubre).

## Errores frecuentes

| Síntoma | Causa | Solución |
|---|---|---|
| La plataforma sale atenuada | no es destino | marcarla en Target Platforms |
| El Build pide compilador | el proyecto tiene C++ o plugins nativos | instalar la cadena de herramientas o quitarlos |
| Va bien en el editor y mal exportado | otro dispositivo | medir en el dispositivo real |
| Un exportado no incluye un archivo | lo excluyó la cocción | revisar el Build Report |

## Lo que este capítulo no pudo comprobar

- Una exportación completa a cada plataforma: ninguna se ejecutó al escribir el manual.
- Los requisitos de las tiendas de aplicaciones.
- La estructura exacta de la carpeta exportada en cada sistema.

## Fuentes en el repositorio

`docs/editor/build-settings.md`, `docs/shipping.md`, `docs/profiling.md`, `docs/mcp/guide/post-processing.md`,
`docs/device-tiers.md`, `docs/editor/recorder.md`, `docs/editor/version-control.md`.

---

# Capítulo 12. Aplicar el estilo PlayStation 1 en JasperEngine

Este capítulo explica cómo conseguir el aspecto de los juegos de la primera PlayStation (1994-2000)
**dentro de JasperEngine**, en tus propios proyectos. No crea un juego nuevo: te da los ajustes, el
orden de trabajo y las reglas de contenido para que cualquier escena tuya se vea así.

Índice

1. Qué es el estilo PS1 y qué parte pone el motor
2. Qué necesitas
3. Receta rápida (10 minutos)
4. Paso a paso detallado
5. Recetas de material y de pantalla
6. Cámaras estilo PS1
7. Interfaz (HUD) y textos en español e inglés
8. Cómo preparar el contenido (modelos, texturas, escenarios)
9. Errores frecuentes
10. Lo que este capítulo no pudo comprobar
11. Fuentes en el repositorio

---

## 1. Qué es el estilo PS1 y qué parte pone el motor

El aspecto PS1 no es un solo efecto. Es la suma de las limitaciones de la máquina. Una parte se
consigue con **shaders** (programas de dibujo) y otra con **cómo haces tu contenido**. Un shader no
puede convertir un modelo moderno de 50 000 triángulos en uno de 700.

| Característica de la PS1 | Cómo se consigue en JasperEngine | Dónde se ajusta |
|---|---|---|
| Los vértices "tiemblan": el dibujo trabajaba con píxeles enteros | shader `library:ps1`, parámetros `snapWidth`, `snapHeight`, `snapStrength` | material del objeto |
| Las texturas se deforman en polígonos grandes (sin corrección de perspectiva) | `library:ps1`, parámetro `affine` | material |
| Texturas pequeñas y sin suavizado: se ven los cuadrados (téxeles) | `library:ps1` siempre lee la textura sin filtrar; `texturePixels` la reduce | material y tu imagen |
| Pocos colores por textura | `textureLevels` (32 niveles = color de 15 bits) | material |
| Luz calculada en los vértices, no en cada píxel | `library:ps1` usa luz por vértice | material |
| Resolución baja (240 líneas) | `library:ps1_screen`, parámetros `lines` y `columns` | escena (pase de post-proceso) |
| Color de 15 bits con trama (dithering) | `library:ps1_screen`, parámetro `dither` | escena |
| Bordes negros de la pantalla de televisión | `library:ps1_screen`, `barsX` y `barsY` | escena |
| Transparencias de la consola (suma, resta, promedio) | `library:ps1`, opciones `SEMI_ADD`, `SEMI_SUBTRACT`, `SEMI_AVERAGE`, `SEMI_QUARTER` | material |
| Árboles, vallas y banderines recortados | `library:ps1`, opción `CUTOUT` | material |
| Niebla para esconder la distancia | componente `Fog` | escena |
| Cámaras fijas, de raíl, de carreras | script `demos/ps1/lua/ps1cam.lua` | tu proyecto |
| Pocos polígonos, texturas de 64 a 256 píxeles, iluminación pintada | tu contenido | capítulos 4 y 5, y la sección 8 |

El motor **no imita** una cosa: la consola no tenía z-buffer y ordenaba los polígonos de uno en uno,
y por eso a veces se ve un polígono mal ordenado. JasperEngine usa z-buffer y esos fallos no aparecen.

## 2. Qué necesitas

1. El editor con los shaders PS1. Está publicado en la página **Releases** del repositorio
   (etiqueta `ps1-editor-windows-x64`, archivo `JasperEngine-PS1-Editor-windows-x64.zip`). Los
   shaders están en la rama `claude/ps1-graphics`; un editor compilado de otra rama puede no
   traerlos.
2. Comprobar que el editor los trae: al elegir un shader en un material debe aparecer **PS1 Style**
   (categoría **Stylized**), y entre los shaders de post-proceso **PS1 Screen**.
3. Un proyecto con al menos una escena 3D (capítulo 1).

Qué deberías ver: en el selector de shaders del material, la entrada **PS1 Style**. Si no está, el
editor no es el de la rama PS1 (ver el apartado 9).

## 3. Receta rápida (10 minutos)

1. Abre tu escena 3D.
2. Selecciona un objeto con malla (por ejemplo un cubo). En el **Inspector**, en el componente de
   malla, abre el material y en **Shader** elige **PS1 Style**.
3. En **Base map** asigna una textura pequeña (64x64 o 128x128).
4. Con **nada seleccionado**, el Inspector muestra los ajustes de la escena; en **Post-processing**
   añade el pase `library:ps1_screen` (ver el apartado 4.4 si no encuentras el botón).
5. Pulsa **Play** y observa la **Game view**.

Qué deberías ver: la imagen con píxeles grandes y colores limitados, y el objeto con las esquinas
algo temblorosas cuando se mueve. El efecto de pantalla se ve en la Game view; en la Scene view puede
no verse.

## 4. Paso a paso detallado

### 4.1 Preparar la escena y la ventana

Los juegos de la época eran 4:3.

1. En la **Game view** elige el formato 4:3. (Por comandos: la herramienta `configure_game_view`
   con `aspect: "4:3"`.)
2. Para que el juego exportado también abra en 4:3: **Project Settings**, sección **Player**, ancho
   960 y alto 720. (Por comandos: `set_project_settings` con `player.window_width` 960 y
   `player.window_height` 720, tal como lo hace `demos/ps1/build_demo.py`.)
3. Fondo de la escena: un color de cielo plano. Los ajustes de escena `background_color` y
   `global_illumination_color` / `global_illumination_intensity` (el ambiente) se editan con el
   Inspector sin nada seleccionado o con `set_scene_settings`. En la demo: cielo [0.55, 0.66, 0.86]
   y ambiente 0.75 para un exterior diurno; ambiente 0.07 para un sótano oscuro.

### 4.2 El material PS1 Style (`library:ps1`)

1. Selecciona el objeto y abre su material en el Inspector.
2. En **Shader** elige **PS1 Style**. (Por comandos: la propiedad
   `submeshes[0].material.shader` con el valor `"library:ps1"`; el valor `""` vuelve al shader
   normal.)
3. En **Base map** (`shaderTextures.u_baseTexture`) asigna la imagen.
4. Ajusta los parámetros. El Inspector muestra el nombre entre comillas:

| Parámetro (nombre del Inspector) | Nombre interno | Valor por defecto | Qué hace |
|---|---|---|---|
| Base colour | `baseColor` | blanco | tiñe todo el objeto |
| Tiling (xy) and offset (zw) | `tiling` | 1, 1, 0, 0 | repite la textura (x, y) y la desplaza (z, w) |
| Vertex grid width | `snapWidth` | 320 | rejilla horizontal a la que saltan los vértices |
| Vertex grid height | `snapHeight` | 240 | rejilla vertical |
| Vertex wobble | `snapStrength` | 1 | 0 sin temblor, 1 temblor completo |
| Texture warping | `affine` | 1 | 0 textura correcta, 1 deformación PS1 |
| Texture size limit (0: off) | `texturePixels` | 0 | reduce la textura a ese tamaño máximo (por ejemplo 64) |
| Texture colour levels (0: off) | `textureLevels` | 0 | niveles por canal (32 = 15 bits) |

Opciones (casillas, `shaderFeatures`):

| Opción (nombre del Inspector) | Nombre interno | Qué hace |
|---|---|---|
| Vertex colour | `VERTEX_COLOR` | multiplica por el color de los vértices del modelo |
| Cut out transparent texels | `CUTOUT` | descarta los téxeles con transparencia (árboles, vallas) |
| Double brightness (mid grey is neutral) | `MODULATE_2X` | duplica el brillo: el gris medio no cambia la textura |
| Semi-transparency: add | `SEMI_ADD` | suma: fuego, destellos |
| Semi-transparency: subtract | `SEMI_SUBTRACT` | resta: sombras bajo los personajes |
| Semi-transparency: average | `SEMI_AVERAGE` | mitad y mitad: agua, cristal |
| Semi-transparency: add a quarter | `SEMI_QUARTER` | suma un cuarto: halos suaves |

Elige **una sola** opción `SEMI_*` por material.

Qué deberías ver: al subir `snapStrength` y bajar `snapWidth` y `snapHeight` (por ejemplo 80 y 60)
las esquinas saltan con claridad cuando el objeto o la cámara se mueven; con `affine` en 1, una
textura en un suelo grande se estira y se dobla al acercarte.

Cómo se calcula cada cosa (para entender los ajustes):

- **Temblor.** Cada vértice, ya proyectado, se redondea al punto más cercano de una rejilla de
  `snapWidth` x `snapHeight` puntos. Una rejilla de 320x240 es la resolución habitual de la consola;
  una más baja exagera el efecto.
- **Textura deformada.** El shader entrega la coordenada de textura sin corrección de perspectiva
  (se interpola en la pantalla). Con `affine` entre 0 y 1 se mezclan las dos.
- **Téxeles duros.** El shader lee siempre el nivel 0 de la textura, desde el centro del téxel, sin
  filtrar, sea cual sea el filtro de la importación de la textura.
- **Luz por vértice.** La luz se calcula en los vértices y se interpola. Un objeto con este shader no
  se ilumina píxel a píxel.

### 4.3 Sombras, luces y qué esperar

Los objetos con `library:ps1` proyectan y reciben la luz de forma limitada: el shader usa luz por
vértice. Para sombras bajo los personajes el estilo de la época usa una "mancha" plana:

1. Crea un plano pequeño bajo el personaje con una textura circular gris.
2. Material `PS1 Style` con la opción `SEMI_SUBTRACT`.
3. En el componente de malla desactiva **receiveLights** y **castShadows** del plano (por
   comandos: las propiedades `receiveLights` y `castShadows` del componente `mesh` a `false`).
4. Haz que siga al personaje con un script (capítulo 3) y colócalo un poco por encima del suelo
   (0.03 m) para que no parpadee.

### 4.4 El pase de pantalla PS1 Screen (`library:ps1_screen`)

Es un **pase de post-proceso**: un programa que procesa la imagen final de la cámara antes de
mostrarla. Lee la imagen y la reduce a pocos píxeles, recorta los colores a 5 bits por canal y
añade la trama.

Con el Inspector: con nada seleccionado, ajustes de la escena, **Post-processing**. La lista de pases
personalizados es el ajuste `post_process`; el documento de post-proceso no indica el nombre exacto
del botón para añadir un pase, así que, si no lo encuentras, usa una de estas dos vías:

Por comandos (formato de lote, un JSON por línea; guarda estas líneas como `ps1.ndjson`):

```
{"tool":"set_scene_settings","arguments":{"settings":{"post_process":[{"shader":"library:ps1_screen","uniforms":{"lines":240}}]}}}
```

```
jasperengine-editor batch --continue --project <carpeta del proyecto> < ps1.ndjson
```

Con Lua (por ejemplo en un script de la cámara; ejemplo del manual):

```lua
-- ejemplo del manual
local pass = PostProcessPass()
pass.shader = "library:ps1_screen"
pass:setUniform("lines", 240.0)
scene.postProcessPasses = { pass }
```

Parámetros del pase:

| Nombre del Inspector | Nombre interno | Por defecto | Qué hace |
|---|---|---|---|
| Vertical resolution | `lines` | 240 | líneas de la imagen (120 a 720) |
| Horizontal resolution (0: from the aspect) | `columns` | 0 | columnas; 0 las calcula según el formato; la consola usó 256, 320, 368, 512 y 640 |
| Dither | `dither` | 1 | cantidad de trama (0 a 1) |
| Side borders | `barsX` | 0 | bordes negros laterales (fracción de la pantalla, hasta 0.25) |
| Top and bottom borders | `barsY` | 0 | bordes negros arriba y abajo |

Cambiar un parámetro en juego: `scene:setPostProcessUniform(índice, nombre, valor)` y activar o
desactivar un pase: `setPostProcessPassEnabled(índice, activado)` (según la documentación de
post-proceso).

Atención al coste: cada pase personalizado es una pasada completa de pantalla; no apiles pases
innecesarios (documentación de post-proceso, tabla de costes).

Qué deberías ver: un mosaico visible de píxeles grandes, bandas de color en los degradados y una trama
fina en las zonas planas. Con `lines` 120 el mosaico es el doble de grande que con 240.

### 4.5 Niebla, fondo y distancia de dibujado

La PS1 dibujaba poco y escondía el final con niebla o con el color del cielo.

1. Añade un objeto con el componente `Fog`.
2. Tipo lineal (`linear`): `linearStart` (donde empieza) y `linearEnd` (donde tapa todo) en metros;
   color igual al del cielo. Valores de la demo: aldea 22 y 80, carrera 35 y 110, sótano 8 y 24 con un
   color casi negro.
3. En la cámara, la distancia lejana (`far`) algo mayor que `linearEnd`.

Qué deberías ver: lo lejano se funde con el cielo sin línea de corte.

### 4.6 Texturas para este shader

1. Tamaño: 64x64, 128x128 o 256x256. Un atlas por personaje (cara, torso, brazos, piernas en una
   imagen) es lo típico de la época.
2. Colores: de 16 a 256 por imagen, sin degradados suaves. Con Python y Pillow:
   `Image.open("a.png").convert("RGB").quantize(256).convert("RGB").save("b.png")`
   (ejemplo del manual; Pillow es una biblioteca externa).
3. La luz va **pintada** en la textura: sombra bajo la barbilla, pliegues, brillo en botones.
4. Imágenes con transparencia (árboles, banderines): activa `CUTOUT`.
5. Si la imagen es mayor, `texturePixels` (por ejemplo 128) la reduce sin tocar el archivo, y
   `textureLevels` en 32 recorta sus colores. Es una aproximación: una foto reducida se ve
   moderna, no de PS1.

### 4.7 Modelos para este shader

Reglas del apartado 8. Sobre el shader: el material pide dos juegos de datos del modelo (UV y color de
vértice); un modelo sin coordenadas de textura se ve mal.

## 5. Recetas de material y de pantalla

| Quieres | Material (`library:ps1`) | Pase `library:ps1_screen` |
|---|---|---|
| PS1 clásica, el aspecto más marcado | `snapWidth` 160, `snapHeight` 120, `affine` 1, `textureLevels` 32 | `lines` 240, `dither` 1 |
| PS1 tardía, más limpia | `snapWidth` 320, `snapHeight` 240, `affine` 0.5 | `lines` 240, `columns` 512 |
| Efecto discreto, juego moderno con guiño retro | `snapStrength` 0.3, `affine` 0 | `lines` 360, `dither` 0.5 |
| Personaje con atlas | `textureLevels` 32 | igual |
| Modelo con color de vértice pintado para PS1 | opción `VERTEX_COLOR` y `MODULATE_2X` | igual |
| Hojas, vallas, banderines | opción `CUTOUT` | igual |
| Sombra de mancha | opción `SEMI_SUBTRACT` | igual |
| Fuego, fogonazo, destello | opción `SEMI_ADD` | igual |
| Agua, cristal | opción `SEMI_AVERAGE` | igual |
| Halo suave | opción `SEMI_QUARTER` | igual |
| Pantalla de televisión con bordes | sin cambios | `barsY` 0.05 (juego diurno), `barsX` y `barsY` 0.02 (terror) |

Los valores de las dos primeras filas son recomendaciones de este manual, no valores medidos en una
consola.

## 6. Cámaras estilo PS1

El archivo `demos/ps1/lua/ps1cam.lua` del repositorio trae cuatro estilos. Cópialo a la carpeta
`lua` de tu proyecto y cárgalo con `require("ps1cam")`.

| Función | Estilo | Cuándo |
|---|---|---|
| `ps1cam.fixed(self, planos, x, z)` | planos fijos que cambian por zona | terror con cámaras fijas |
| `ps1cam.rail(self, raíl, x, z, balanceo)` | la cámara avanza por un raíl según el avance del jugador | plataformas en pasillo |
| `ps1cam.chase(self, x, z, fx, fz, distancia, altura)` | detrás del coche | carreras |
| `ps1cam.follow(self, x, y, z, fx, fz, dt, distancia, altura)` | tercera persona con retardo | aventura |

`self` es el script de la cámara y debe tener `self.go` (el `GameObject` de la cámara) y `self.cam`
(su `Camera`). La cámara debe tener marcado `useTarget`; el script mueve su posición y su `target`.

Ejemplo de cámara fija con dos zonas (ejemplo del manual, a partir de `SotanoGame.lua`):

```lua
-- ejemplo del manual
local ps1cam = require("ps1cam")

---@class CamaraSotano : ScriptInstance
local CamaraSotano = {}

local PLANOS = {
    { maxZ = 100, minZ = 0.5, eye = { 4.6, 3.6, 5.6 }, target = { -0.8, 0.8, 0 } },
    { maxZ = 0.5, minZ = -100, eye = { -4.7, 3.3, 1.8 }, target = { 1.0, 0.8, -2.8 } },
}

function CamaraSotano:init()
    self.go = GameObject(self.scene, self.entity)
    self.cam = Camera(self.scene, self.entity)
    RegisterEngineEvent(self, "onUpdate")
end

function CamaraSotano:onUpdate()
    local jugador = GameObject.find("Hero").position
    ps1cam.fixed(self, PLANOS, jugador.x, jugador.z)
end

return CamaraSotano
```

Qué deberías ver: al cruzar la línea z = 0.5 la imagen "corta" a otro plano, sin movimiento
intermedio, como en un juego de terror de la época.

Ajustes de la cámara usados en la demo: ángulo vertical `yfov` 0.9 (radianes), distancia lejana `far` 220.

## 7. Interfaz (HUD) y textos en español e inglés

1. Un HUD en una escena 3D **no se queda en pantalla**: los componentes de interfaz de una escena 3D
   viven en el mundo. El HUD va en una **escena de tipo UI** enlazada a la escena de juego como
   escena hija (en la demo: `create_scene` con `type: "UI"` y `set_child_scene`). Capítulo 8.
2. Fuente retro: `builtin:pixel`.
3. Escalado: en los ajustes de la escena, `canvas_scaler` en modo `scale_with_screen_size` con
   referencia 960x720.
4. Los textos del HUD de la demo están en español e inglés: la tecla `L` cambia el idioma y la
   elección se guarda con `PlayerPrefs` (clave `ps1demo.lang`). La tabla de textos está en
   `demos/ps1/lua/common.lua`. Para un juego tuyo, el sistema de localización de verdad es el del
   capítulo 10; la demo usa una tabla de Lua por simplicidad.

## 8. Cómo preparar el contenido (modelos, texturas, escenarios)

Medidas sacadas de cuatro personajes de juegos de la época y de un modelo de aficionado (solo cifras):

| Muestra | Triángulos | Texturas |
|---|---|---|
| Personaje de plataformas | 732 | 64x128 y 64x64, de 6 a 16 colores |
| Enemigo de terror | 628 | dos de 256x256, 168 y 224 colores |
| Protagonista de terror A | 712 | una de 256x256, 393 colores |
| Protagonista de terror B | 745 | dos de 256x256, 239 y 255 colores, y color por vértice |

Reglas:

1. **Personajes**: de 500 a 900 triángulos; el detalle va en el contorno (pelo, manos, botas).
2. **Piezas rígidas**: animar torso, brazos, muslos y piernas como piezas que giran en la articulación
   (capítulo 6) es lo típico de la época; Crash Bandicoot usó animación por vértices.
3. **Escenario**: pocos polígonos, pero **subdivide suelos y paredes grandes** (en cuadrados de 1 a 2
   metros): un polígono grande se deforma mucho con `affine` 1.
4. **Plantas y vallas**: planos cruzados con textura recortada (`CUTOUT`).
5. **Luz pintada**: en la textura y en el color de vértice (opción `VERTEX_COLOR`).
6. **Escala y origen**: pies del personaje en el origen (capítulo 4).
7. **Salas pequeñas** en juegos de cámara fija; en aventura, salas conectadas; en pasillos, un
   recorrido guiado. Tomb Raider usaba una rejilla de sectores de 1024 unidades, alturas de 256 y luz
   precalculada en los vértices.

La guía de contexto histórico está en `docs/shaders/ps1-guia.es.md` (con las fuentes de cada dato).

## 9. Errores frecuentes

| Síntoma | Causa probable | Solución |
|---|---|---|
| No aparece **PS1 Style** entre los shaders | el editor no es el de la rama PS1 | usa el de la página Releases (etiqueta `ps1-editor-windows-x64`) |
| La imagen no cambia de resolución | falta el pase `library:ps1_screen` o no se ve en la Scene view | míralo en la Game view o pulsa Play |
| El objeto sale sin textura o negro | modelo sin UV, o sin **Base map** | asigna la textura; comprueba que el modelo tiene coordenadas de textura |
| Las texturas se doblan demasiado | polígonos muy grandes con `affine` 1 | subdivide o baja `affine` |
| Una sombra de mancha parpadea | está pegada al suelo | súbela 0.03 m |
| El HUD no se ve | está en la escena 3D | ponlo en una escena UI hija (apartado 7) |
| Las opciones `SEMI_*` se pisan | hay más de una activada | deja una sola |
| El fuego no brilla | falta `SEMI_ADD` o tiene fondo opaco | usa una textura con fondo negro y `SEMI_ADD` |
| El temblor no se nota | `snapStrength` bajo o rejilla muy fina | sube `snapStrength` y baja `snapWidth` y `snapHeight` |

## 10. Lo que este capítulo no pudo comprobar

- Los clics exactos del Inspector para añadir un pase de post-proceso: la documentación solo dice que
  el ajuste se edita en el Inspector; por eso se dan también la vía de comandos y la de Lua.
- Que el formato 4:3 y el tamaño de ventana se elijan donde se dice sin usar comandos: las vías de
  comandos son las que se usaron en la demo.
- El editor publicado no se ha abierto en un Windows real; el flujo de compilación solo comprueba
  que la línea de comandos arranca.
- Los valores de las recetas "tardía" y "discreta" son recomendaciones, no medidas.
- La demo (cuatro niveles) se probó en un entorno Linux con Wine, no en Windows.

## 11. Fuentes en el repositorio

- `engine/shaderlib/library/ps1.frag`, `ps1.vert`, `ps1.glsl`, `ps1_depth.vert`, `ps1_screen.frag`
- `docs/shaders/ps1.es.md`, `docs/shaders/ps1-guia.es.md`
- `docs/mcp/guide/shaders.md`, `docs/mcp/guide/post-processing.md`, `docs/mcp/guide/atmosphere.md`
- `demos/ps1/build_demo.py`, `demos/ps1/lua/ps1cam.lua`, `demos/ps1/lua/common.lua`, `demos/ps1/README.md`

---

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
