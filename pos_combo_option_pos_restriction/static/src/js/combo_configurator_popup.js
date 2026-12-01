/** @odoo-module **/

import { ComboConfiguratorPopup } from "@point_of_sale/app/store/combo_configurator_popup/combo_configurator_popup";
import { patch } from "@web/core/utils/patch";

/**
 * Return a normalized list of POS config IDs from a Many2many value.
 * In the POS cache the field is normally an array of integer IDs, but this
 * also tolerates [id, display_name] values and relational records.
 *
 * @param {Array|undefined|null} value
 * @returns {number[]}
 */
function getPosConfigIds(value) {
    if (!Array.isArray(value)) {
        return [];
    }
    return value
        .map((item) => {
            if (Number.isInteger(item)) {
                return item;
            }
            if (Array.isArray(item) && Number.isInteger(item[0])) {
                return item[0];
            }
            if (item && Number.isInteger(item.id)) {
                return item.id;
            }
            return null;
        })
        .filter((id) => id !== null);
}

patch(ComboConfiguratorPopup.prototype, {
    /**
     * Hide a combo choice when the product has the current POS configuration
     * in product.template.pos_invisible_ids.
     *
     * The standard method already removes inactive products; this patch keeps
     * that behavior and adds the POS-specific restriction.
     */
    getAvailableComboLines(combo) {
        const currentPosId = this.pos.config.id;

        return super.getAvailableComboLines(combo).filter((comboLine) => {
            const product = this.pos.db.product_by_id[comboLine.product_id[0]];
            if (!product) {
                return false;
            }

            const invisiblePosIds = getPosConfigIds(product.pos_invisible_ids);
            return !invisiblePosIds.includes(currentPosId);
        });
    },
});
