from datetime import date, datetime

from odoo.tests import TransactionCase, tagged

from ..models.hijri import format_hijri, to_hijri


@tagged('post_install', '-at_install')
class TestHijri(TransactionCase):

    def test_conversion(self):
        self.assertEqual(to_hijri(date(2026, 12, 27)), (1448, 7, 18))
        self.assertEqual(to_hijri(date(2024, 3, 11)), (1445, 9, 1))
        self.assertIsNone(to_hijri(date(1900, 1, 1)))

    def test_format(self):
        self.assertEqual(format_hijri(date(2026, 12, 27), 'ar_001'), '18 رجب 1448 هـ')
        self.assertEqual(format_hijri(date(2026, 12, 27), 'en_US'), '18 Rajab 1448 AH')
        self.assertEqual(format_hijri(False), '')
        self.assertEqual(format_hijri(date(2100, 1, 1)), '')

    def test_report_helper(self):
        report = self.env['ir.actions.report'].with_context(tz='Asia/Riyadh')
        self.assertEqual(report._hijri('2026-12-27', 'en_US'), '18 Rajab 1448 AH')
        self.assertEqual(report._hijri(datetime(2026, 12, 26, 22, 0), 'en_US'), '18 Rajab 1448 AH')
        self.assertEqual(report._hijri(None), '')
        action = report.create({'name': 'Hijri', 'model': 'res.partner', 'report_name': 'amnet_hijri_date.test'})
        self.assertEqual(action._get_rendering_context(action, self.env.user.partner_id.ids, {})['hijri']('2026-12-27', 'ar'), '18 رجب 1448 هـ')
