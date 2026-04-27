# -*- coding: utf-8 -*-

from odoo import models, fields, api


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    allowed_tag_ids = fields.Many2many('res.partner.category', compute='_compute_allowed_tags')

    def _compute_allowed_tags(self):
        print("f2")
        settings_tags = self.env['ir.config_parameter'].sudo().get_param('customer_tag_ids', '[]')
        for record in self:
            record.allowed_tag_ids = [(6, 0, eval(settings_tags))]