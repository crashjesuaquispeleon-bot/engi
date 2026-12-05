# Cómo se hacían los gráficos de PS1, y cómo acercarse a ellos

Complemento de [ps1.es.md](ps1.es.md). Un shader cambia cómo se dibuja un modelo, no el modelo:
para que el resultado sea fiel, la geometría, las texturas y las cámaras también tienen que seguir
las costumbres de la época.

## La máquina

| Característica | Dato | En el motor |
|---|---|---|
| Resolución | de 256×224 a 640×240 (progresivo) | `ps1_screen`: `lines`, `columns` |
| VRAM | 1 MB para pantalla y texturas | texturas pequeñas |
| Página de textura | 256×256 téxeles | atlas de 256×256 como máximo |
| Formatos | paleta de 16 colores (4 bits), de 256 (8 bits) o color directo de 15 bits | cuantizar el PNG; `textureLevels` 32 |
| Modulación | téxel × color de vértice / 128 (128 es neutro, más aclara) | `VERTEX_COLOR` + `MODULATE_2X` |
| Dithering | tabla 4×4, solo en polígonos con Gouraud o modulados | `ps1_screen`: `dither` (aquí afecta a toda la imagen) |
| Semitransparencia | B/2+F/2, B+F, B−F, B+F/4 | `SEMI_AVERAGE`, `SEMI_ADD`, `SEMI_SUBTRACT`, `SEMI_QUARTER` |
| Coordenadas | el rasterizador solo admite píxeles enteros | `snapWidth`, `snapHeight`, `snapStrength` |
| Perspectiva | texturas interpoladas en 2D, sin corrección | `affine` |
| Profundidad | sin z-buffer: tabla de ordenación por polígono | no se imita (el motor usa z-buffer) |

## Modelos

Medidas de cuatro personajes extraídos de juegos de la época y de un modelo hecho por un aficionado
(solo cifras; esos archivos no forman parte del motor y tienen dueño: no los publiques en tu juego):

| Muestra | Triángulos | Texturas |
|---|---|---|
| Personaje de plataformas | 732 | 64×128 y 64×64, de 6 a 16 colores, más una paleta de colores planos |
| Enemigo de terror | 628 | dos de 256×256, 168 y 224 colores |
| Protagonista de terror A | 712 | una de 256×256, 393 colores |
| Protagonista de terror B | 745 | dos de 256×256, 239 y 255 colores, y color por vértice |
| Casa (aficionado) | 2008 | imágenes mucho mayores que 256×256: no son propias del hardware |

Reglas que salen de ahí y de las fuentes:

- **Personaje:** 500 a 900 triángulos. Crash tenía unos 512 polígonos, casi todos sin textura, con
  color en las esquinas; solo las manchas y los cordones usaban textura.
- **Piezas rígidas:** los juegos de terror de la época suelen animar piezas separadas (torso, brazo,
  antebrazo, muslo, pierna) que giran en la articulación. Crash usó animación por vértices a 30 fps.
- **Siluetas:** el detalle va en el contorno (pelo, manos, botas), no en arrugas.
- **Escenario:** pocos polígonos grandes, pero subdivididos cerca de la cámara para que la textura
  no se doble demasiado. Árboles, vallas y hojas son planos con recorte (`CUTOUT`).

## Texturas

- Atlas por personaje: cara, torso, brazos, piernas y objetos en una sola imagen.
- **La luz se pinta en la textura:** sombras bajo la barbilla, pliegues, brillos en botones.
- 16 o 256 colores. Con Pillow: `imagen.quantize(256)`.
- Sin filtrado: cada téxel se ve como un cuadrado.
- Escenarios: baldosas repetibles de 64×64 o 128×128, con ruido y bordes marcados.

## Mapas y escenarios

- **Terror (cámaras fijas):** habitaciones pequeñas con fondos prerrenderizados y personajes en
  tiempo real delante. La cámara del juego tiene que coincidir con la del render, y se usan máscaras
  de profundidad para pasar por detrás de objetos. El director de Resident Evil contó que el primero
  admitía 8 planos por sala y el segundo 16, y que las luces y cuadros sugerían lo que había tras una
  esquina.
- **Aventura (Tomb Raider):** salas en una rejilla de sectores de 1024×1024 unidades, alturas en
  pasos de 256, luz precalculada en los vértices, páginas de textura de 256×256 y portales entre
  salas para dibujar solo lo visible.
- **Plataformas en pasillo (Crash):** la cámara va sobre un raíl, la visibilidad se calculaba de
  antemano (unos 800 polígonos visibles en el primer juego, 1300 en los siguientes) y paredes,
  árboles y giros tapaban lo lejano.
- **Niebla o fundido a color** para ocultar la distancia de dibujado: niebla de la escena.

El motor no tiene fondos prerrenderizados con máscara de profundidad; las salas se hacen en 3D.

## Cámaras

`demos/ps1/lua/ps1cam.lua` trae cuatro estilos; cópialo a la carpeta `lua` de tu proyecto:

| Función | Estilo |
|---|---|
| `ps1cam.fixed(self, planos, x, z)` | terror: planos fijos que cambian por zona |
| `ps1cam.rail(self, rail, x, z, sway)` | plataformas: raíl según el avance |
| `ps1cam.chase(self, x, z, fx, fz)` | carreras: detrás del coche |
| `ps1cam.follow(self, x, y, z, fx, fz, dt)` | aventura: tercera persona con retardo |

## Recetas de material (`library:ps1`)

| Para | Ajustes |
|---|---|
| Personaje con atlas | `textureLevels` 32, `affine` 1 |
| Modelo con textura moderna | `texturePixels` 128, `textureLevels` 32 |
| Modelo con color por vértice | `VERTEX_COLOR`; `MODULATE_2X` si los colores se hicieron para PS1 (128 neutro) |
| Hojas, vallas | `CUTOUT` |
| Sombra de mancha | `SEMI_SUBTRACT` |
| Fuego, fogonazo | `SEMI_ADD` |
| Cristal, agua | `SEMI_AVERAGE` |
| Halo suave | `SEMI_QUARTER` |

`texturePixels` no reduce polígonos y `textureLevels` no crea una paleta de 256 colores: son
aproximaciones. Un modelo moderno de 50 000 triángulos seguirá pareciendo moderno.

## Fuentes

- [psx-spx, GPU](https://forge.chapril.org/ABelliqueux/psx-spx.github.io/src/branch/master/docs/graphicsprocessingunitgpu.md)
- [Especificaciones técnicas de PlayStation](https://en.wikipedia.org/wiki/PlayStation_technical_specifications)
- [Pikuma: how to make PS1 graphics](https://pikuma.com/blog/how-to-make-ps1-graphics)
- [Andy Gavin: Making Crash Bandicoot, parte 3](https://all-things-andy-gavin.com/2011/02/04/making-crash-bandicoot-part-3/)
- [TRosettaStone (formato de Tomb Raider)](https://opentomb.github.io/TRosettaStone3/trosettastone.html)
- [80.lv: las esquinas de Resident Evil](https://80.lv/articles/resident-evil-director-explained-how-simple-tricks-made-corners-work-on-ps1)
- [Fondos prerrenderizados con profundidad](https://www.jmeiners.com/pre-rendered-backgrounds/)
