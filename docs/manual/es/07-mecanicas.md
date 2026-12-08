# Capítulo 7. Mecánicas de juego

Aquí se combinan componentes y scripts para que el juego haga cosas: moverse, chocar, recoger, morir,
guardar.

## 7.1 Física: cuerpos y colliders

- 3D: **Rigidbody** (motor Jolt). 2D: **Rigidbody 2D** (Box2D). No se mezclan.
- Un *collider* es una entrada de la lista `colliders` del cuerpo, no un componente aparte.
- Un cuerpo sin ningún collider no choca.
- Tipo de cuerpo:
  - **dynamic**: lo mueve la física (personaje, cajas).
  - **static**: suelos y escenario, no se mueve.
  - **kinematic**: lo mueves tú con script y empuja a los demás.
- Un personaje dinámico necesita un collider estático bajo sus pies.
- No adivines tamaños: deja que el collider se ajuste a la malla.

Con comandos (opcional): `edit_colliders` crea el cuerpo y su collider en el mismo objeto
(`body_type` y `add`).

## 7.2 Mover un personaje

Con física, se cambia su velocidad. Con el patrón de la documentación para 2D:

```lua
-- ejemplo del manual (propiedades de lua-api.md: linearVelocity del Rigidbody2D)
function Jugador:onUpdate()
    local x = 0
    if Input.isKeyPressed(Input.KEY_RIGHT) then x = x + 1 end
    if Input.isKeyPressed(Input.KEY_LEFT)  then x = x - 1 end
    self.body.linearVelocity = Vector2(x * self.velocidad, self.body.linearVelocity.y)
end
```

`self.body` sería un `Rigidbody2D(self.scene, self.entity)` creado en `init`. En 3D existe
`linearVelocity` como `Vector3` (`setLinearVelocityXYZ(x, y, z)` evita crear objetos cada fotograma).
Cambia las velocidades en `onFixedUpdate` si quieres que dependan del paso fijo de la física.

Sin física (movimiento "a mano"): cambiar `go.position` como en el capítulo 3.

## 7.3 Detectar choques

Define estos métodos en el script del objeto:

| Método | Cuándo |
|---|---|
| `onCollisionEnter(self, collision)` / `Stay` / `Exit` | tocar otro cuerpo (3D) |
| `onTriggerEnter(self, other)` / `Stay` / `Exit` | entrar en una zona sin chocar (3D) |
| `onCollisionEnter2D`, `onTriggerEnter2D`... | lo mismo en 2D |

Un *trigger* es un collider que no bloquea: sirve para monedas, zonas de meta, puertas.

## 7.4 Recoger objetos y enemigos con prefabs

1. Haz la moneda (o el enemigo) como GameObject con collider en modo trigger.
2. Conviértela en prefab (capítulo 2).
3. Colócala varias veces en la escena arrastrando el prefab, o créala por script con
   `GameObject.instantiate`.
4. En su script, en `onTriggerEnter`, suma puntos y destruye el objeto.

## 7.5 Estados del juego

Un patrón sencillo: una tabla con el estado (`"menu"`, `"jugando"`, `"fin"`) y comprobarla en `onUpdate`.
Para cambiar de nivel, `SceneManager.loadScene`. Para que un objeto sobreviva al cambio,
`DontDestroyOnLoad`.

## 7.6 Mecánicas ya hechas

El motor incluye sistemas listos que conviene conocer:

- **Diálogos** con ramas y variables: `docs/dialogue.md`, **Window > Dialogue**.
- **Navegación** (NavMesh, agentes que buscan camino): `docs/mcp/guide/navigation.md`, **Window > AI >
  Navigation**.
- **Tilemaps** para niveles 2D: `docs/tilemaps.md`.
- **Partículas**: `docs/particles-pixel.md`, **Window > Visual Effects > Particle Effect**.
- **Red** (multijugador): `docs/mcp/guide/networking.md`.
- **Cámara**: seguimiento y sacudida, capítulo 9.

## 7.7 Guardar la partida

`SaveGame.write("slot1", datos)` y `SaveGame.read("slot1")`. Detalle en el capítulo 10.

## 7.8 Probar sin jugar a mano

El motor puede grabar entradas y reproducirlas (`docs/input-recording.md`) y tiene pruebas de juego
(`docs/game-tests.md`). Útil cuando el juego crece.

## Errores frecuentes

| Síntoma | Causa | Solución |
|---|---|---|
| El personaje atraviesa el suelo | falta collider estático | añadirlo |
| El trigger no se activa | uno de los dos no tiene cuerpo, o el trigger no está marcado | revisar ambos |
| Se mezcla 2D con 3D y nada choca | son mundos distintos | usar solo uno |
| El collider no encaja | tamaño puesto a mano | volver a ajustarlo a la malla |
| El método de colisión no se llama | falta el collider o el nombre está mal escrito | revisar el nombre exacto |

## Lo que este capítulo no pudo comprobar

- El ejemplo de movimiento 2D no se ejecutó.
- Cómo marcar un collider como trigger en el Inspector (el campo exacto).
- `GameObject.destroy` con el objeto de un trigger: ver `lua-api.md`.

## Fuentes en el repositorio

`docs/mcp/guide/physics.md`, `docs/mcp/guide/lua-api.md`, `docs/mcp/guide/prefabs.md`,
`docs/dialogue.md`, `docs/tilemaps.md`, `docs/input-recording.md`, `docs/game-tests.md`.
