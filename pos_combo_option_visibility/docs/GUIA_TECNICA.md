# Guía técnica — pos_combo_option_visibility

Documento interno. Explica qué falla en Odoo 17, por qué el módulo se limita a
lo que se limita, y cómo diagnosticarlo en producción.

La documentación de uso está en el [README](../README.md).

---

## 1. El problema

Desmarcar **Disponible en TPV** en un producto lo saca de la parrilla, pero si
ese producto es opción de un combo, el camarero lo sigue viendo y lo sigue
pudiendo vender.

No es un error de configuración. Son dos piezas del core que no están alineadas.

## 2. Los dos filtros del core

| Dónde | Método | Qué comprueba |
| --- | --- | --- |
| Parrilla de productos | `PosDB.shouldAddProduct` | `active` y `available_in_pos` |
| Selector de combo | `ComboConfiguratorPopup.getAvailableComboLines` | solo `active` |

## 3. Por qué el producto llega al navegador

`pos.config.get_limited_products_loading()` carga los productos con el dominio
de disponibilidad y **después** hace una unión con todos los productos que
cuelgan de una línea de combo. Esa unión solo mira `active`.

Consecuencia: **ninguna restricción a nivel de producto puede filtrar opciones
de combo en servidor**, ni `available_in_pos` ni un campo propio como
`pos_invisible_ids`. El producto siempre entra en la sesión si es opción de un
combo cargado.

Este módulo no toca el servidor. Filtra en el selector, que es donde se decide
qué ve el camarero.

## 4. Qué hace el módulo

Parchea `getAvailableComboLines`:

1. Llama primero a `super` (compatibilidad con otros parches).
2. Descarta las opciones cuyo producto no está cargado, está archivado o no
   tiene `available_in_pos`.
3. Si no queda ninguna opción, devuelve la lista original y avisa una vez por
   combo en consola.
4. Si algo lanza una excepción, devuelve la lista original (fail open).

## 5. Lo que NO hace

- **No filtra por TPV.** `available_in_pos` es global: afecta a todos los TPV
  de todas las compañías.
- **No es una barrera de seguridad.** El producto sigue en memoria del
  navegador.
- **No filtra por `pos_invisible_ids`.** Si un producto tiene
  `available_in_pos = true`, este módulo no lo oculta nunca.

## 6. Fallos conocidos

| Síntoma | Causa | Acción |
| --- | --- | --- |
| La opción sigue saliendo | Sesión cargada antes del cambio | Cerrar sesión, cerrar pestañas, `Ctrl + F5` |
| La opción sigue saliendo | `available_in_pos` sigue a `true` | Comprobar en consola (sección 7) |
| Salen todas las opciones aunque estén desmarcadas | Todas ocultas: se mantiene la lista | Ver aviso en consola, revisar configuración del combo |
| `Filter skipped after an unexpected error` | Excepción en el filtro | Copiar el error de consola y revisar |

## 7. Diagnóstico desde la consola del TPV

¿El producto está en la sesión y cómo está marcado?

```js
posmodel.db.product_by_id[ID].available_in_pos
```

¿En cuántas líneas de combo aparece?

```js
Object.values(posmodel.db.combo_line_by_id)
  .filter(l => l.product_id[0] === ID).length
```

¿Entró por la parrilla o por la unión de combos?

```js
posmodel.db.get_product_by_category(0).some(p => p.id === ID)
```

Para trazar todo lo que se oculta, poner `VERBOSE = true` en el JS, reimportar
el módulo y recargar.

## 8. Cómo extenderlo a visibilidad por TPV

`pos.config` se carga con lista de campos vacía, así que cualquier campo Studio
que tenga llega al navegador sin tocar el servidor. El diseño previsto (v3):

1. Campo Studio `x_studio_combo_hidden_product_ids` en `pos.config`, M2M a
   `product.template`.
2. Acción (planificada o automatizada) que lo rellena desde
   `pos_invisible_ids`.
3. `isSelectableOption` recibe también `this.pos.config` y rechaza los
   productos cuyo template está en ese campo.

El punto de parche no cambia; solo cambia el criterio.
