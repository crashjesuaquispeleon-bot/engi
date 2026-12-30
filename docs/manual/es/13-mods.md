# 13. Mods

Un **mod** es una carpeta que el jugador copia dentro de tu juego para cambiarlo, como en
Minecraft Java. Puede sustituir archivos (imágenes, sonidos, scripts) y añadir código Lua.

## Activarlo (tú, como creador)

1. En el editor abre **Project Settings** y busca la sección **Scripting**.
2. Marca **Mod Support** (**Soporte de mods**).
3. Exporta el juego para Windows o Linux.

Si no lo marcas, el juego no carga ningún mod.

> **Cuidado:** un mod puede ejecutar cualquier cosa que tu juego pueda ejecutar. No es una zona
> aislada. Avisa a tus jugadores de que instalen solo mods de confianza, y no lo actives en juegos
> con cuentas, compras o tablas de puntuación.

## Hacer un mod (el jugador)

Junto a la carpeta `assets` del juego exportado, crea esto:

```
mods/
  mi-mod/
    mod.json
    mod.lua
    assets/
    lua/
```

`mod.json` (puede ser simplemente `{}`):

```json
{
    "name": "Mi mod",
    "version": "1.0",
    "priority": 0,
    "enabled": true
}
```

### Cambiar una imagen o un sonido

Busca el archivo en la carpeta `assets` del juego y copia el tuyo en `mi-mod/assets` con **la misma
ruta y el mismo nombre**. Ejemplo: `assets/fondo.png` se sustituye con `mi-mod/assets/fondo.png`.

### Añadir código

`mod.lua` se ejecuta al arrancar el juego:

```lua
local mod = {}

function mod:onUpdate()
    -- esto corre en cada fotograma
end

RegisterEngineEvent(mod, "onUpdate")

print("Mi mod está cargado")
```

### Varios mods

Si dos mods cambian el mismo archivo, gana el de `priority` más alta. Para apagar un mod pon
`"enabled": false` o borra su carpeta. Los cambios se ven al reiniciar el juego.

## Límites

- El botón **Play** del editor no carga mods: se prueban con el juego exportado.
- No hay menú dentro del juego para activarlos.
- En móvil y web no hay una forma práctica de añadirlos.

## Lo que este capítulo no pudo comprobar

No se probó con un juego exportado real. Tampoco se comprobó que todos los tipos de recurso se
sustituyan igual: algunos pueden cambiar de formato o de nombre al exportar.
