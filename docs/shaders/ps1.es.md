# Gráficos estilo PS1

Dos shaders de la biblioteca dan el aspecto de la primera PlayStation.

| Efecto | Shader | Parámetro (por defecto) |
|---|---|---|
| Vértices que "tiemblan" | `library:ps1` (material) | `snapWidth` (320), `snapHeight` (240), `snapStrength` (1) |
| Texturas que se deforman (mapeo afín) | `library:ps1` | `affine` (1) |
| Téxeles duros, sin filtrado ni mipmaps | `library:ps1` | siempre |
| Luz por vértice (Gouraud) | `library:ps1` | siempre; modo `none` para no usar luces |
| Baja resolución | `library:ps1_screen` (post-proceso) | `lines` (240) |
| Resolución horizontal de la consola (256, 320, 512...) | `library:ps1_screen` | `columns` (0: según el formato) |
| Límite de tamaño y de colores de la textura | `library:ps1` | `texturePixels` (0), `textureLevels` (0) |
| Modulación de la consola (128 neutro) | `library:ps1`, opciones `VERTEX_COLOR`, `MODULATE_2X` | |
| Color de 15 bits con dithering 4x4 | `library:ps1_screen` | `dither` (1) |
| Bordes negros | `library:ps1_screen` | `barsX` (0), `barsY` (0) |
| Recorte de téxeles transparentes (banderines, vallas) | `library:ps1`, opción `CUTOUT` | |
| Semitransparencia: suma (fuego), resta (sombras), promedio (agua, humo) | `library:ps1`, opciones `SEMI_ADD`, `SEMI_SUBTRACT`, `SEMI_AVERAGE`, `SEMI_QUARTER` (una a la vez) | |

Cómo se hacían los modelos, texturas, escenarios y cámaras: [ps1-guia.es.md](ps1-guia.es.md).

## Cómo usarlo

1. En el material de cada objeto 3D, elige el shader **PS1 Style** (`library:ps1`) y asigna la textura
   en **Base map**. Las texturas pequeñas (64x64 a 256x256) se ven más auténticas.
2. En los ajustes de la escena, añade a los pases de post-proceso (`post_process`):

```json
{"post_process": [{"shader": "library:ps1_screen"}]}
```

O desde Lua:

```lua
local pass = PostProcessPass()
pass.shader = "library:ps1_screen"
scene.postProcessPasses = { pass }
```

3. Opcional: activa la niebla de la escena para el horizonte típico de la época.

## Consejos

- La deformación de texturas se nota más en polígonos grandes y vistos de lado (suelos, paredes).
  Los juegos de PS1 los subdividían; baja `affine` si molesta.
- Los objetos con `library:ps1` proyectan sombras, pero no las reciben (igual que en la consola,
  que no tenía sombras en tiempo real de este tipo).
- Una rejilla más baja (`snapWidth` 160, `snapHeight` 120) exagera el temblor.
