/** @odoo-module **/

import { patch } from "@web/core/utils/patch";
import { DateTimeField } from "@web/views/fields/datetime/datetime_field";

export function formatHijri(value) {
    if (!value?.isValid) {
        return "";
    }
    try {
        return value
            .reconfigure({ outputCalendar: "islamic-umalqura" })
            .toLocaleString({ day: "numeric", month: "long", year: "numeric" });
    } catch {
        return "";
    }
}

patch(DateTimeField.prototype, {
    get hijriText() {
        return this.values.map(formatHijri).filter(Boolean).join(" → ");
    },
});
