{
    "name": "GoodNews · Charms: PdV según stock",
    "summary": "Hide each charm on the open points of sale whose warehouse has no stock, "
               "twice a day (11:00 and 23:00 Madrid time)",
    "version": "17.0.1.0.0",
    "category": "Sales/Point of Sale",
    "author": "Isabella Maffi",
    "website": "https://github.com/goodnews-data/goodnews-odoo-addons/tree/main/gn_charms_pos_stock",
    "license": "LGPL-3",
    "depends": ["point_of_sale", "stock", "mail"],
    "data": [
        "data/actions.xml",
    ],
    "application": True,
    "installable": True,
}
