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
