# Capítulo 5. Texturas, materiales y shaders

## 5.1 Conceptos

- **Textura**: una imagen que se pega sobre un modelo.
- **Material**: guarda cómo se pinta una superficie: color, textura, brillo, metal, transparencia.
- **Shader**: el programa de dibujo que usa el material. Sin elegir ninguno se usa el shader normal
  ("Lit", con iluminación realista).

## 5.2 Formatos de imagen

png, jpg, tga, bmp, gif, psd, hdr, tif/tiff, exr (solo en el editor), svg y ktx2 (`docs/textures.md`).
Para pixel art y para el estilo PS1 se usa **png**.

## 5.3 Importar una imagen

1. Copia el archivo a la carpeta del proyecto o arrástralo a la **Project window**.
2. Al seleccionarla, el Inspector muestra sus ajustes de importación (se guardan en el `.meta`, sección
   `import.textureImporter`).
3. El editor la "cocina" por plataforma: la convierte a un formato comprimido (KTX2) con su cadena de
   mipmaps. La original no cambia.

Ajustes que menciona la documentación: tipo de textura, canal de alfa, volteo del canal verde (mapas de
normales), **Max Size**. La lista completa y sus nombres exactos están en `docs/textures.md`.

## 5.4 Crear y asignar un material

1. En la Project window: **Assets > Create** (la lista de la ventana no incluye "Material" entre sus
   entradas; los materiales también se crean desde el componente de malla). Un objeto con malla
   tiene un material por cada "submalla" (submesh).
2. Selecciona el objeto, abre el componente de malla en el Inspector y edita el material de la submalla:
   color base, textura, metal, rugosidad.
3. Con comandos (opcional): `create_material path="materials/rojo.material" values={...}` y
   `set_properties entity="Coche" values={"mesh": {"submeshes[0].material.shader": "library:ps1"}}`
   (el primero es de `docs/mcp/guide/materials.md`; el segundo es el que usa la demo PS1).

Qué deberías ver: la superficie cambia de aspecto en la Scene view y la Game view.

## 5.5 Materiales realistas (PBR)

El shader normal admite capas opcionales: **clearcoat** (barniz), **sheen** (tela), **anisotropy**
(metal cepillado), **iridescence**, **transmission** (vidrio), **volume**, **specular** y **hex** (rompe
la repetición visible de una textura). Cada una se enciende con `enabled` y no cuesta nada mientras está
apagada (`docs/mcp/guide/materials.md`). Para empezar basta con color, textura, metal y rugosidad.

## 5.6 Pintar texturas

El motor no es un programa de dibujo. Opciones:

- Pixel art: Aseprite (el motor lee `.aseprite`, `docs/aseprite.md`) o Piskel/LibreSprite.
- Foto o ilustración: GIMP, Krita, Photoshop (el motor lee `.psd`).
- Texturas generadas: el motor trae un editor de **materiales procedurales** (**Assets > Create >
  Procedural Material**; `docs/editor/procedural-material.md`) y herramientas de síntesis
  (`docs/mcp/guide/texture-synthesis.md`).
- Paletas: `docs/palettes.md`.

Para texturas de estilo antiguo (PS1): tamaño 64, 128 o 256 píxeles, pocos colores, luz pintada.
Detalle en el capítulo 12, apartado 8.

## 5.7 Shaders incluidos

Los shaders de la biblioteca se eligen con **Shader** en el material y se escriben como
`library:<nombre>`. Los de estilo PS1 son `library:ps1` y `library:ps1_screen`. La lista completa se genera en
`docs/shaders/library.md` con `jasperengine-editor shaders --library all --doc docs/shaders/library.md`.

## 5.8 Escribir tu propio shader

Los shaders se escriben en GLSL con una cabecera de manifiesto (`@shader`, `@property`, `@feature`,
`@state`) y viven en `engine/shaderlib` (los de la biblioteca) o en tu proyecto. Debe funcionar en
las cinco APIs gráficas del motor sin shaders de cómputo. Es un tema avanzado: léelo en
`docs/mcp/guide/shaders.md` y copia como modelo `engine/shaderlib/library/ps1.frag`.

## Errores frecuentes

| Síntoma | Causa | Solución |
|---|---|---|
| La textura sale negra | modelo sin UV, o ruta mal puesta | revisar UV y el campo de textura |
| Se ve borrosa | filtro suave y mipmaps | para pixel art, importar sin filtrado o usar `library:ps1` |
| La transparencia no recorta | el material no usa alfa | usar un shader con recorte (en PS1: opción `CUTOUT`) |
| Un cambio de material no se ve | cambiaste otro submesh | `submeshes[N]` es una por submalla |

## Lo que este capítulo no pudo comprobar

- Dónde está exactamente el comando para crear un material en el menú del editor (la documentación
  lo hace con el Inspector de la malla o con comandos).
- Los nombres de los ajustes de importación de texturas en el Inspector real.

## Fuentes en el repositorio

`docs/textures.md`, `docs/mcp/guide/textures.md`, `docs/mcp/guide/materials.md`,
`docs/mcp/guide/shaders.md`, `docs/editor/procedural-material.md`, `docs/aseprite.md`,
`docs/palettes.md`, `docs/shaders/ps1.es.md`.
