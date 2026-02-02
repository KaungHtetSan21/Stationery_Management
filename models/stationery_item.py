from odoo import models, fields

class StationeryItem(models.Model):
    _name = 'stationery.item'
    _description = 'Stationery Item'
    _rec_name = 'name'

    name = fields.Char(string='Item Name', required=True)
    code = fields.Char(string='Item Code')
    description = fields.Text(string='Description')
    unit = fields.Char(string='Unit')
    uom_id = fields.Many2one('uom.uom', string='Unit of Measure',required=True)
    active = fields.Boolean(default=True)
