{
    "name": "GN - Archivar",
    "summary": "Archive / unarchive on models that come without it (POS discounts first)",
    "description": """
Data-only module (importable on Odoo Online / Cloudodoo).

Odoo only offers Archive / Unarchive and the "Archived" filter when a model has
an ``active`` field. Custom fields must start with ``x_``, but the ORM and the
web client treat a boolean ``x_active`` exactly like ``active`` (it is what
Studio uses on its own models). This module adds ``x_active`` to models that
come without archiving.

Covered models:

* ``pos.custom.discount`` (POS discount buttons, Webkul ``pos_custom_discounts``).

Every existing record stays active on install, so nothing changes until someone
archives a record. An archived record disappears everywhere: list views, the
POS and any integration that reads the model (GN Tools).
""",
    "version": "17.0.1.1.0",
    "author": "Isabella Maffi",
    "website": "https://github.com/goodnews-data/goodnews-odoo-addons/tree/main/gn_archivar",
    "license": "LGPL-3",
    "category": "Hidden/Tools",
    "depends": ["pos_custom_discounts"],
    "data": [
        "data/pos_custom_discount.xml",
        "views/pos_custom_discount_views.xml",
    ],
    "installable": True,
    "application": False,
}
