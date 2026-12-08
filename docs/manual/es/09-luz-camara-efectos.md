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
