# Capítulo 4. Modelar: conseguir y usar modelos 3D

**JasperEngine no es un programa de modelado.** No tiene herramientas para esculpir ni editar polígonos.
Los modelos se crean en otro programa y se importan. Este capítulo explica cómo.

## 4.1 Formatos que acepta

- `.gltf` y `.glb` (el recomendado).
- `.fbx` (el editor lo convierte a `.glb`).
- `.obj`.

(`docs/model-loading.md`, `docs/meshes.md`.)

## 4.2 Dónde modelar

Cualquier programa que exporte a glTF/GLB. Blender es gratuito y exporta glTF directamente. Este manual
no incluye tutoriales de Blender: busca "Blender low poly tutorial" para aprender a modelar.

Reglas básicas que facilitan la importación:

1. **Pies en el origen** y el personaje mirando hacia delante.
2. **Escala real**: 1 unidad = 1 metro. Una persona mide unos 1,8.
3. **Desplegado UV** (cada vértice con coordenadas de textura). Sin UV la textura no se aplica.
4. **Pocos triángulos** (ver el capítulo 12 para cifras de la época PS1).
5. Aplica transformaciones antes de exportar (escala 1, rotación 0).

## 4.3 Importar un modelo al proyecto

1. Copia el `.glb` a la carpeta del proyecto, o arrástralo a la **Project window**.
2. Espera a que el distintivo (badge) del modelo pase de *queued/cooking* a *cooked*: el editor lo
   procesa en segundo plano y la barra de estado lo indica.
3. Arrastra el modelo a la **Scene view** o a la **Hierarchy**. Se crea un GameObject con sus piezas.

Con comandos (opcional): `import_files` copia archivos al proyecto (la documentación lo nombra para
copiar archivos `.ies`).

Qué deberías ver: el modelo en la escena, con el tamaño que tenía al exportar.

## 4.4 Ajustes de importación

Cada modelo tiene un archivo `.meta` con sus ajustes (`import.modelImporter`). Los valores por defecto
están en **Project Settings > Mesh**, por plataforma. El editor "cocina" cada modelo: reescribe su
geometría con meshoptimizer para que ocupe menos y cargue antes. El original nunca se modifica.

- **Project Settings > Mesh > Cache Size** limita la caché; **Clear Mesh Cache** la vacía.
- Al exportar, cada plataforma recibe su versión cocinada.

## 4.5 Mallas básicas sin salir del editor

Con **GameObject** puedes crear primitivas (cubo, esfera...). La documentación consultada no lista las
primitivas exactas; el menú real las muestra. Sirven para maquetar un nivel antes de tener modelos.

## 4.6 Colliders y escala

Un modelo no choca por sí solo. Necesita un Rigidbody con collider (capítulo 7). Los tamaños del collider
están en unidades locales de la malla y se multiplican por la escala del objeto: no los corrijas a mano.

## 4.7 Niveles de detalle (LOD)

El motor puede usar versiones más sencillas del modelo según la distancia (`docs/lod.md`). Para empezar
no es necesario.

## 4.8 Voxels y terreno

Si prefieres un mundo de bloques o un paisaje, el motor tiene herramientas propias: `docs/voxels.md` y
`docs/terrain.md`. Quedan fuera de este manual por su extensión.

## Errores frecuentes

| Síntoma | Causa | Solución |
|---|---|---|
| El modelo sale enorme o diminuto | escala distinta al exportar | exportar a 1 unidad = 1 m |
| Sin textura | falta UV o material | desplegar UV; asignar material (capítulo 5) |
| El modelo aparece de lado | ejes distintos | corregir al exportar |
| Tarda en verse "cocinado" | se procesa en segundo plano | esperar al distintivo *cooked* |

## Lo que este capítulo no pudo comprobar

- Las primitivas disponibles en el menú **GameObject**.
- Cómo arrastrar modelos exactamente (se asume el mismo gesto que en Unity).
- Los ajustes concretos de **Project Settings > Mesh**.

## Fuentes en el repositorio

`docs/model-loading.md`, `docs/meshes.md`, `docs/lod.md`, `docs/mcp/guide/meshes.md`,
`docs/mcp/guide/physics.md`.
