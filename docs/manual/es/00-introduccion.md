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
