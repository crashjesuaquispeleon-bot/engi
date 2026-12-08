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
