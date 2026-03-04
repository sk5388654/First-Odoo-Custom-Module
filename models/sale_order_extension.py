from odoo import models, fields


class SaleOrder(models.Model):

    _inherit = "sale.order"

    details = fields.Text(string="Details")
    test = fields.Text(string="Test Field")
    status = fields.Selection([
        ('draft', 'Draft'),
        ('sent', 'Sent'),
        ('sale', 'Sale'),
        ('done', 'Done'),
        ('cancelled', 'Cancelled')
    ], string="Status", default='draft')

