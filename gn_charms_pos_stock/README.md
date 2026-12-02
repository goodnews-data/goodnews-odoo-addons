# GoodNews · Charms: PdV según stock (`gn_charms_pos_stock`)

Los **charms** (categoría del TPV «Charms», id 331) solo se ven en las cajas de las tiendas que **tienen stock**. Dos veces al día, a las **11:00 y a las 23:00 de Madrid**, se revisa cada charm y se le pone o se le quita la restricción en el campo «PdV» del producto (`pos_invisible_ids`).

**Autora:** Isabella Maffi · Odoo 17.0 · sustituye a la acción de servidor 1915 y al cron 207 hechos a mano en producción (01/12/2026).

## Cómo funciona

- Solo cuentan los PdV **abiertos** (`x_studio_open`, la columna «Activo» de la lista de cajas). A los **cerrados nunca** se les pone restricción, y si tenían alguna, se les quita.
- El stock se cuenta en **todo el almacén** del PdV (todas sus ubicaciones internas), no solo en la ubicación de venta de la caja. Por ejemplo, el Aeropuerto de Barcelona vende desde TIENDA pero guarda el stock en ALMACEN PL.-1.
- Con stock 0 o negativo, el charm queda restringido en ese PdV. Con stock, sin restricción.
- Por cada charm que cambia, deja una **nota en el chatter** con los PdV restringidos y los liberados. Cada pasada deja una línea en el registro técnico: «Charms restriction by stock: N products checked, N changed».
- Compañías: 1, 7, 8 y 12.

## Por qué un cron cada hora

La acción planificada «Charms: restringir PdV según stock (11:00 y 23:00)» se lanza **cada hora**, pero solo trabaja cuando en Madrid son las 11 o las 23. El resto de horas sale sin hacer nada. Un cron diario o de 12 horas se movería una hora con el cambio de horario (Isabella, 01/12/2026).

## Parámetros del sistema (opcionales)

| Parámetro | Por defecto | Para qué |
|---|---|---|
| `gn_charms_pos_stock.pos_categ_id` | `331` | Categoría del TPV de los charms. |
| `gn_charms_pos_stock.company_ids` | `1,7,8,12` | Compañías que se revisan, separadas por comas. |

En una base nueva, donde los ids sean otros, basta con crear estos parámetros.

## Instalar

| Base de datos | Qué hacer |
|---|---|
| **La de GoodNews de 2026** | Importar `gn_charms_pos_stock.zip` y luego `python tools/retirar_cron_charms.py prod apply`. Ese script archiva el cron hecho a mano (207), pone el del módulo con el usuario GoodNews Buddy (para que las notas sigan saliendo con el mismo autor) y lo arranca en la siguiente hora en punto. Guarda copia y se deshace con `undo`. |
| **Base nueva o migrada** | Antes tiene que existir el campo `x_studio_open` de `pos.config` (lo trae `gn_pos_config_base`). Después, `gn_charms_pos_stock.zip`. Si se quiere que las notas las firme Buddy, cambiar el usuario de la acción planificada. |

**Actualizar:** cambiar el código, subir la versión en `__manifest__.py`, `python tools/empaquetar.py gn_charms_pos_stock --out dist` e importar el zip. La acción planificada no se actualiza sola, para no moverle el horario ni el usuario. Su código solo llama a la acción `gn_charms_pos_stock.action_restrict`, así que normalmente no hace falta tocarla.

**Fuera de este módulo:** el stock negativo no se corrige aquí.
