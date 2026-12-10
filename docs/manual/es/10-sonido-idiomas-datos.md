# Capítulo 10. Sonido, idiomas y datos guardados

## 10.1 Sonido

- Un GameObject con **Audio Source** reproduce un clip.
- Todo sonido pasa por un **grupo del mezclador** (una "bus" con volumen en dB, silencio, solo y hasta 8
  efectos) dentro de un árbol bajo **Master**. El proyecto tiene un activo **Audio Mixer** (`.mixer`)
  elegido en **Project Settings > Audio**. Un proyecto creado con este editor empieza con
  `audio/Main.mixer`.
- Los scripts cambian el mezclador con **parámetros expuestos**, `AudioMixer.setFloat("MusicVolume", -80)`,
  y con **snapshots**, `AudioMixer.transitionTo("Gameplay", 0.65)`.
- Los clips de música de 1 MiB o más se reproducen en streaming automáticamente.
- Formatos: WAV, OGG, MP3, FLAC.
- Crear un mezclador: **Create > Audio Mixer** en la Project window.

Pasos mínimos:

1. Copia el sonido al proyecto.
2. Crea un GameObject y añade **Audio Source** con el clip.
3. Para dirigirlo a un grupo, elige su **Output** (en comandos: `outputGroup: "Music"`).
4. Pulsa Play y escucha.

El motor mide los sonidos (volumen, picos, silencios, bucles) con `analyze_audio`; sirve para
revisar sin oído (`docs/mcp/guide/sound.md`).

## 10.2 Idiomas dentro de tu juego

Hay tablas de cadenas:

1. **Create > Localization > String Table** en la Project window: crea `Nombre.stringtable` con un
   espacio de nombres (el nombre del archivo), un idioma de origen y entradas `{key, text, context,
   max_chars}`.
2. Cada traducción es `Nombre.<idioma>.translation` junto a ella (estado `translated` o `needs_review`).
3. Una clave global es `<espacio>.<clave>` (`ui.menu.play`). Una clave sin espacio usa la **Default Table**
   (Project Settings > Localization).
4. En Lua:

```lua
-- de docs/localization.md
local etiqueta = Localization.get("menu.play")
Localization.setLanguage("es")   -- recordado con Remember Language Choice; "" = el del dispositivo
```

5. Los textos usan formato ICU: `{nombre}`, `{n, number}`, plurales con `{n, plural, one {# moneda}
   other {# monedas}}` y selecciones con `select`. Las reglas de plural vienen de CLDR 49.
6. Hay HTML UI y Text con claves, captura de textos que faltan y pseudo-idiomas para pruebas.

**Atención**: si cambias el texto de origen, las traducciones pasan a `needs_review` pero se siguen
mostrando.

Para algo pequeño, una tabla de Lua también sirve: `demos/ps1/lua/common.lua` guarda
`TEXT = { es = {...}, en = {...} }` y la tecla `L` cambia el idioma.

## 10.3 El idioma del editor

**Edit > Preferences > General > Editor Language**: `en` (inglés, por defecto) o `es` (español). Traduce menús, ventanas y botones principales; el resto sigue en inglés. Se guarda en los ajustes del editor. En macOS la barra de menús es nativa y queda en inglés.

## 10.4 Ajustes pequeños: PlayerPrefs

`PlayerPrefs.getInt/setInt/getString/setString(clave, valor)` y `PlayerPrefs.save()` tras un cambio
importante. Úsalo para volumen, idioma, última pestaña. Una tabla se guarda con `Json.encode`.

## 10.5 Partidas guardadas: SaveGame

Una **ranura** (slot) tiene un nombre de 1 a 48 caracteres `a-z`, `0-9`, `_`, `-` en minúsculas.

```lua
-- de docs/saved-data.md
local ok, err = SaveGame.write("slot1", {level = "forest", gold = 120},
    {meta = {title = "Bosque - 2h 13m"}})
local datos, info = SaveGame.read("slot1")
if datos then
    self.oro = datos.gold
else
    Log.warn(info.code .. ": " .. info.message)
end
```

Reglas importantes:

- Se guardan booleanos, números, textos, tablas, `Vector2/3/4` y `Quaternion`. **No** funciones, ni ciclos
  ni más de 64 niveles de anidación.
- Una ranura admite hasta 64 espacios de nombres: `SaveGame.write("slot1", inventario, {namespace =
  "inventory"})` guarda el inventario sin pisar lo demás.
- Las escrituras ocurren fuera del hilo principal; `onComplete(ok, err)` avisa al terminar.
- Se conservan varias generaciones con suma de comprobación y se recupera la última válida.
- `SaveGame.version` y `SaveGame.addMigration(n, fn)` permiten actualizar partidas viejas cuando cambias
  el formato.
- Ver las partidas en el editor: **Window > General > Saved Data**.

## Errores frecuentes

| Síntoma | Causa | Solución |
|---|---|---|
| Nombre de ranura rechazado | mayúsculas, espacios | `slot-1` |
| `encode` al guardar | hay una función o un ciclo en los datos | guardar solo datos |
| Falta una traducción | clave inexistente | en una versión de lanzamiento sale vacío, en el editor `⟦clave⟧` |
| La música no baja al llevar el volumen a -80 | el parámetro no está expuesto | exponerlo en el mezclador |

## Lo que este capítulo no pudo comprobar

- El orden de los menús del editor para crear tablas de cadenas y mezclador (salen de la documentación).
- Que `Localization.setLanguage("es")` use ese código exacto en tu tabla.

## Fuentes en el repositorio

`docs/mcp/guide/audio.md`, `docs/mcp/guide/sound.md`, `docs/localization.md`,
`docs/mcp/guide/localization.md`, `docs/saved-data.md`, `docs/mcp/guide/lua-api.md`,
`demos/ps1/lua/common.lua`.
