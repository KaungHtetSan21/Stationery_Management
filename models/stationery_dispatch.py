from odoo import models, fields
from odoo.exceptions import UserError

class StationeryDispatch(models.Model):
    _name = 'stationery.dispatch'
    _description = 'Stationery Dispatch'

    name = fields.Char(
        string='Dispatch No',
        default='New',
        readonly=True
    )

    request_id = fields.Many2one(
        'stationery.request',
        string='Stationery Request',
        required=True,
        ondelete='cascade'
    )

    dispatch_date = fields.Datetime(
        string='Dispatch Date',
        default=fields.Datetime.now
    )

    line_ids = fields.One2many(
        'stationery.dispatch.line',
        'dispatch_id',
        string='Dispatch Lines'
    )

    state = fields.Selection([
        ('draft', 'Draft'),
        ('done', 'Done'),
    ], default='draft')

    def action_done(self):
        for rec in self:
            if not self.env.user.has_group(
                'Stationery_Management.group_stationery_vendor'
            ):
                raise UserError("Only Vendor can dispatch.")

            rec.state = 'done'
            rec.request_id.state = 'dispatched'

    def create(self, vals):
        if vals.get('name') == 'New':
            vals['name'] = self.env['ir.sequence'].next_by_code(
                'stationery.dispatch'
            )
        return super().create(vals)
