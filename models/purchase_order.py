# -*- coding: utf-8 -*-

from odoo import  models,fields


class PurchaseOrder(models.Model):
    _inherit = 'purchase.order'

    allowed_tag_id = fields.Many2many('res.partner.category', compute='_compute_allowed_tag')

    def _compute_allowed_tag(self):
        print("f1")
        settings_tags = self.env['ir.config_parameter'].sudo().get_param('vendor_tag_ids', '[]')
        for record in self:
            record.allowed_tag_id = [(6, 0, eval(settings_tags))]




