from odoo import models, fields, api

class StationeryRequestLine(models.Model):
    _name = 'stationery.request.line'
    _description = 'Stationery Request Line'

    request_id = fields.Many2one(
        'stationery.request',
        string='Stationery Request',
        ondelete='cascade',
        required=True
    )


    item_id = fields.Many2one(
        'stationery.item',
        string='Item',
        required=True
    )

    quantity = fields.Float(
        string='Quantity',
        required=True,
        default=1.0
    )

    uom_id = fields.Many2one(
        'uom.uom',
        related='item_id.uom_id',
        string='UoM',
        store=True,
        readonly=True
    )


    note = fields.Char(string='Remark')
        # Item change ဖြစ်ရင် UOM auto fill
    @api.onchange('item_id')
    def _onchange_item_id(self):
        if self.item_id:
            self.uom_id = self.item_id.uom_id