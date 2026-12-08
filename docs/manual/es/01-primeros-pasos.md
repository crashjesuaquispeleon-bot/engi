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
