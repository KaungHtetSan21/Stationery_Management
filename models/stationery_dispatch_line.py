from odoo import models, fields, api
from odoo.exceptions import UserError

class StationeryDispatchLine(models.Model):
    _name = 'stationery.dispatch.line'
    _description = 'Stationery Dispatch Line'

    dispatch_id = fields.Many2one(
        'stationery.dispatch',
        required=True,
        ondelete='cascade'
    )

    request_line_id = fields.Many2one(
        'stationery.request.line',
        string='Request Line',
        required=True
    )

    item_id = fields.Many2one(
        related='request_line_id.item_id',
        store=True,
        readonly=True
    )

    uom_id = fields.Many2one(
        related='request_line_id.uom_id',
        store=True,
        readonly=True
    )

    quantity = fields.Float(
        string='Dispatched Quantity',
        required=True
    )

    @api.constrains('quantity')
    def _check_quantity(self):
        for rec in self:
            if rec.quantity > rec.request_line_id.quantity:
                raise UserError(
                    "Dispatched quantity cannot exceed requested quantity."
                )
