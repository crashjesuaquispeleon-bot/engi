# Demo PS1

Tres niveles originales con los shaders `library:ps1` y `library:ps1_screen`
(ver `docs/shaders/ps1.es.md`):

| Tecla | Nivel | Controles |
| --- | --- | --- |
| 1 | Aldea (plataformas) | flechas/WASD mover, espacio saltar |
| 2 | Carrera | flechas/WASD conducir |
| 3 | Sótano (terror, cámaras fijas) | flechas/WASD girar y andar, espacio disparar |

`Esc` cierra el juego.

## Generar el proyecto

Las texturas, modelos y escenas no están en el repositorio: los crea el script con el editor.

```
JASPER_EDITOR=<jasperengine-editor> python3 demos/ps1/build_demo.py <carpeta vacía>
```

Después se abre la carpeta con el editor, o se exporta con
`jasperengine-editor export --project <carpeta> --out <salida> --platform windows --backend opengl`.
