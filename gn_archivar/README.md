# gn_archivar (17.0.1.1.0)

**Qué hace:** añade **Archivar / Desarchivar** y el filtro **«Archived»** a modelos que no los traen.

**Autora:** Isabella Maffi · Odoo 17.0 · módulo solo de datos (se instala con **Aplicaciones → Importar módulo**).

## Modelos cubiertos

| Modelo | Pantalla | Desde |
|---|---|---|
| `pos.custom.discount` | Punto de venta → Configuración → POS Discount (acción 802) | 17.0.1.0.0 |

## Cómo funciona

- Odoo solo muestra el archivado cuando un modelo tiene un campo llamado `active`. Los campos que creamos nosotros tienen que empezar por `x_`, pero Odoo trata un booleano **`x_active`** igual que `active` (es lo que usa Studio en sus modelos). El módulo crea ese campo, sin Python.
- **No es el campo «Activo» de Studio** (`x_studio_active_1`). Ese lo usa el cron 166 de descuentos programados y no se toca.
- Al instalar, **todos los registros que ya existen quedan activos**. Se rellena con SQL solo lo que está vacío, para no cambiar la fecha de modificación (el cron 166 elige los descuentos por `write_date`). Volver a importar el zip no desarchiva nada.
- Los descuentos nuevos se crean activos.
- **Un registro archivado desaparece de todas partes:** la lista, el TPV (no se carga en la caja) y la GN Tools (desplegable de descuentos de Eventos). Para recuperarlo: filtro «Archived» → abrir → Acción → Desarchivar.

## Instalar / actualizar

1. `python tools/empaquetar.py gn_archivar --out dist`
2. Odoo → **Aplicaciones → Importar módulo** → `dist/gn_archivar.zip`.

Depende de `pos_custom_discounts` (Webkul).

## Historial

- **17.0.1.0.0 (01/12/2026):** `pos.custom.discount`. Instalado y probado en **test** (183 descuentos activos después de instalar, archivar y desarchivar comprobados, `write_date` intacto).
- **17.0.1.1.0 (02/12/2026):** traducciones en español, francés y catalán (`i18n/`): cinta y filtro «Archivado», campo «Activo (archivar)». Antes salían en inglés. Instalado en test y en **producción** el 02/12/2026 (185/185 descuentos activos, `write_date` intacto).

## Añadir otro modelo

Copiar el bloque de `data/pos_custom_discount.xml` y las vistas de `views/` con el nuevo modelo, subir la versión y comprobar antes en prod (solo leyendo) que el modelo no tiene ya `active` ni `x_active`.
