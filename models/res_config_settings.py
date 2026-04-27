# -*- coding: utf-8 -*-

from odoo import models, fields, api

class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    customer_tag = fields.Many2many('res.partner.category', 'res_config_customer_tag_rel', string='Customer Tags')
    vendor_tag = fields.Many2many('res.partner.category', 'res_config_vendor_tag_rel', string='Vendor Tags')

    def set_values(self):
        super(ResConfigSettings, self).set_values()
        self.env['ir.config_parameter'].sudo().set_param('customer_tag_ids', self.customer_tag.ids)
        self.env['ir.config_parameter'].sudo().set_param('vendor_tag_ids', self.vendor_tag.ids)

    @api.model
    def get_values(self):
        res = super(ResConfigSettings, self).get_values()
        params = self.env['ir.config_parameter'].sudo()

        customer_ids = params.get_param('customer_tag_ids', '[]')
        vendor_ids = params.get_param('vendor_tag_ids', '[]')

        res.update(
            customer_tag=[(6, 0, eval(customer_ids))],
            vendor_tag=[(6, 0, eval(vendor_ids))],
        )
        return res