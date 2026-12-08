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
