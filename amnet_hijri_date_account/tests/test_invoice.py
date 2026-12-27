from odoo.tests import tagged

from odoo.addons.account.tests.common import AccountTestInvoicingCommon


@tagged('post_install', '-at_install')
class TestHijriInvoice(AccountTestInvoicingCommon):

    def test_invoice_pdf_has_hijri(self):
        move = self.init_invoice('out_invoice', products=self.product_a, invoice_date='2026-12-27', post=True)
        html = self.env['ir.actions.report']._render_qweb_html('account.report_invoice', move.ids)[0].decode()
        self.assertIn('Rajab 1448 AH', html)
