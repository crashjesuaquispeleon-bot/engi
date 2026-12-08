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
