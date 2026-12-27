from bisect import bisect
from datetime import date, datetime

from odoo import fields, models

from .ummalqura import MONTH_STARTS, OFFSET

MONTHS = {
    'ar': ('محرم', 'صفر', 'ربيع الأول', 'ربيع الآخر', 'جمادى الأولى', 'جمادى الآخرة', 'رجب', 'شعبان', 'رمضان', 'شوال', 'ذو القعدة', 'ذو الحجة'),
    'en': ('Muharram', 'Safar', 'Rabi al-Awwal', 'Rabi al-Thani', 'Jumada al-Ula', 'Jumada al-Akhirah', 'Rajab', 'Shaban', 'Ramadan', 'Shawwal', 'Dhu al-Qadah', 'Dhu al-Hijjah'),
}


def to_hijri(value):
    rjd = value.toordinal() - 678575
    i = bisect(MONTH_STARTS, rjd) - 1
    if not 0 <= i < len(MONTH_STARTS) - 1:
        return None
    months = i + OFFSET
    return months // 12 + 1, months % 12 + 1, rjd - MONTH_STARTS[i] + 1


def format_hijri(value, lang=None):
    hijri = value and to_hijri(value)
    if not hijri:
        return ''
    year, month, day = hijri
    if (lang or '').startswith('ar'):
        return f"{day} {MONTHS['ar'][month - 1]} {year} هـ"
    return f"{day} {MONTHS['en'][month - 1]} {year} AH"


class IrActionsReport(models.Model):
    _inherit = 'ir.actions.report'

    def _hijri(self, value, lang=None):
        if isinstance(value, str):
            value = fields.Datetime.to_datetime(value) if len(value) > 10 else fields.Date.to_date(value)
        if isinstance(value, datetime):
            value = fields.Datetime.context_timestamp(self, value).date()
        return format_hijri(value if isinstance(value, date) else None, lang or self.env.lang)

    def _get_rendering_context(self, report, docids, data):
        return {**super()._get_rendering_context(report, docids, data), 'hijri': self._hijri}
