# Demo PS1

Cuatro niveles originales con los shaders `library:ps1` y `library:ps1_screen`
(ver `docs/shaders/ps1.es.md` y `docs/shaders/ps1-guia.es.md`):

| Tecla | Nivel | Controles |
| --- | --- | --- |
| 1 | Aldea (plataformas) | flechas/WASD mover, espacio saltar |
| 2 | Carrera | flechas/WASD conducir |
| 3 | Sótano (terror, cámaras fijas) | flechas/WASD girar y andar, espacio disparar |
| 4 | Mansión (galería de personajes) | flechas/WASD girar y acercar la cámara |

`L` cambia el idioma de los textos del juego entre español e inglés (se guarda con `PlayerPrefs`, clave
`ps1demo.lang`). Los textos viven en la tabla `TEXT` de `lua/common.lua`: para añadir un idioma se copia
una de las dos entradas. `Esc` cierra el juego.

## Generar el proyecto

Las texturas, modelos y escenas no están en el repositorio: los crea el script con el editor.

```
JASPER_EDITOR=<jasperengine-editor> python3 demos/ps1/build_demo.py <carpeta vacía>
```

Después se abre la carpeta con el editor, o se exporta con
`jasperengine-editor export --project <carpeta> --out <salida> --platform windows --backend opengl`.
