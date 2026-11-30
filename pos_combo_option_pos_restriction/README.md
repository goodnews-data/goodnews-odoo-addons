# pos_combo_option_pos_restriction (17.0.1.0.0)

**Qué hace:** en el TPV de Odoo 17, quita del selector de opciones de un combo los productos que tienen la tienda actual en **«PdV»** (`product.template.pos_invisible_ids`, los TPV donde el producto NO se ve). Así una opción de combo se puede ocultar solo en algunas tiendas.

- Solo JavaScript del TPV: parchea `ComboConfiguratorPopup.getAvailableComboLines` y respeta el filtro estándar (productos archivados).
- Necesita que exista el campo `pos_invisible_ids` en el producto (lo usa también la GN Tools: Store App, alérgenos, etiquetas).
- Va junto a `pos_combo_option_visibility` (ese filtra por «Disponible en TPV»; este, por tienda).
- **En producción:** instalado (17.0.1.0.0). Autor en el manifiesto: GoodNews.

Hasta el 30/11/2026 solo estaba como zip en el knowledge hub («04 Módulos de Odoo/Visibilidad de opciones de combo»); no tenía repo.
