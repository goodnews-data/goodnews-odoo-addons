{
    "name": "POS Combo Option Visibility",
    "summary": "The combo option selector respects Available in POS",
    "description": """
POS Combo Option Visibility
===========================

In Odoo 17 the product grid hides products that are not available in the POS
(PosDB.shouldAddProduct), but the combo option selector does not: it only
discards archived products (ComboConfiguratorPopup.getAvailableComboLines).

Products referenced by a combo line are also added to the session after the
availability domain has been applied (pos_config.get_limited_products_loading),
so an excluded product still reaches the browser and is still offered inside a
combo.

This module aligns both filters. Visual filter only: it is not a security
boundary.

No configuration: the rule is the "Available in POS" checkbox of the product.
Uninstalling the module restores the standard behaviour.
""",
    "version": "17.0.2.0.1",
    "category": "Point of Sale",
    "author": "Isabella Maffi",
    "website": "https://goodnewsco.es",
    "license": "LGPL-3",
    "depends": ["point_of_sale"],
    "data": [],
    "assets": {
        "point_of_sale._assets_pos": [
            "pos_combo_option_visibility/static/src/js/combo_option_visibility.js",
        ],
    },
    "images": ["static/description/icon.png"],
    "installable": True,
    "application": False,
    "auto_install": False,
}
