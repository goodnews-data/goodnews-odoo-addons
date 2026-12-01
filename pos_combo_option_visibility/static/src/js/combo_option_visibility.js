/** @odoo-module **/

import { ComboConfiguratorPopup } from "@point_of_sale/app/store/combo_configurator_popup/combo_configurator_popup";
import { patch } from "@web/core/utils/patch";

/**
 * Make the combo option selector respect "Available in POS".
 *
 * WHY THIS IS NEEDED
 * ------------------
 * Odoo 17 filters products with two different rules:
 *
 *   - product grid   -> PosDB.shouldAddProduct(), which checks
 *                       `product.active && product.available_in_pos`
 *   - combo selector -> ComboConfiguratorPopup.getAvailableComboLines(), which
 *                       only checks `product.active`
 *
 * On top of that, pos_config.get_limited_products_loading() adds every product
 * referenced by a combo line to the session with a plain union, after the
 * availability domain has already been applied. A product excluded from the
 * POS therefore still reaches the browser and is still offered as a combo
 * option. This patch closes that gap.
 *
 * SCOPE
 * -----
 * Visual filter only. The product stays in the browser memory, exactly like
 * every other product the POS loads. This is not a security boundary.
 *
 * `available_in_pos` is a plain boolean on product.template (not company
 * dependent), so a hidden option is hidden in every POS of every company.
 */

/** Set to true during a test session to trace every hidden option. */
const VERBOSE = false;

const LOG_PREFIX = "[POS Combo Option Visibility]";

/** Products already reported, so a busy POS never floods the console. */
const reportedProductIds = new Set();

/** Combos already warned about, so the popup re-render never repeats it. */
const warnedComboIds = new Set();

/**
 * Tell whether a combo option may be offered to the cashier.
 * An option whose product is missing from the session is also rejected: the
 * order line could not be created anyway.
 *
 * @param {Object|undefined} product
 * @returns {boolean}
 */
function isSelectableOption(product) {
    return Boolean(product?.active && product?.available_in_pos);
}

/**
 * Report a hidden option once per product (only when VERBOSE is on).
 *
 * @param {Object} combo
 * @param {Array} productRef   the [id, display_name] pair of the combo line
 * @param {Object|undefined} product
 */
function reportHiddenOption(combo, productRef, product) {
    if (!VERBOSE || reportedProductIds.has(productRef[0])) {
        return;
    }
    reportedProductIds.add(productRef[0]);
    console.info(LOG_PREFIX, "Combo option hidden: not available in this POS.", {
        combo: combo?.name,
        product: product?.display_name || productRef[1],
        product_id: productRef[0],
    });
}

/**
 * Warn once per combo that every option is unavailable.
 *
 * @param {Object} combo
 */
function warnEmptyCombo(combo) {
    const comboKey = combo?.id ?? combo?.name;
    if (warnedComboIds.has(comboKey)) {
        return;
    }
    warnedComboIds.add(comboKey);
    console.warn(
        LOG_PREFIX,
        "Every option of this combo is unavailable in the POS; the original " +
            "list is kept so the order can still be taken.",
        { combo: combo?.name, combo_id: combo?.id }
    );
}

patch(ComboConfiguratorPopup.prototype, {
    /**
     * Standard hook returning the options of one combo, called on every render
     * of the popup. The base method only discards archived products.
     *
     * Any failure here would block the cashier in the middle of a sale, so the
     * method fails open: on error the unfiltered list is returned.
     */
    getAvailableComboLines(combo) {
        const comboLines = super.getAvailableComboLines(...arguments);
        try {
            const productById = this.pos?.db?.product_by_id;
            if (!productById || comboLines.length === 0) {
                return comboLines;
            }

            const selectableLines = [];
            for (const line of comboLines) {
                const product = productById[line.product_id[0]];
                if (isSelectableOption(product)) {
                    selectableLines.push(line);
                } else {
                    reportHiddenOption(combo, line.product_id, product);
                }
            }

            // Never hand back an empty combo: an option-less combo makes the
            // popup impossible to validate. A visible misconfiguration is
            // better than a blocked cashier.
            if (selectableLines.length === 0) {
                warnEmptyCombo(combo);
                return comboLines;
            }
            return selectableLines;
        } catch (error) {
            console.error(LOG_PREFIX, "Filter skipped after an unexpected error.", error);
            return comboLines;
        }
    },
});
