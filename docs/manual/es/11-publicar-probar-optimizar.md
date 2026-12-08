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
