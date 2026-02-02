from odoo import models, fields, api
from odoo.exceptions import UserError

class StationeryRequest(models.Model):
    _name = 'stationery.request'
    _description = 'Stationery Request'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _order = 'id desc'

    name = fields.Char(
        string='Request No',
        default='New',
        readonly=True,
        tracking=True
    )

    requester_id = fields.Many2one(
        'res.users',
        default=lambda self: self.env.user,
        readonly=True
    )

    department = fields.Char(
        compute='_compute_department',
        store=True
    )

    line_ids = fields.One2many(
        'stationery.request.line',
        'request_id',
        string='Request Items'
    )

    dispatch_ids = fields.One2many(
        'stationery.dispatch',
        'request_id',
        string='Dispatches'
    )

    state = fields.Selection([
        ('draft', 'Draft'),
        ('submitted', 'Submitted'),
        ('approved', 'Approved'),
        ('dispatched', 'Dispatched'),
        ('received', 'Received'),
        ('rejected', 'Rejected'),
    ], default='draft', tracking=True)

    approved_by = fields.Many2one('res.users', readonly=True)
    approved_date = fields.Datetime(readonly=True)

    # -------------------------
    # COMPUTE
    # -------------------------
    @api.depends('requester_id')
    def _compute_department(self):
        for rec in self:
            emp = self.env['hr.employee'].search(
                [('user_id', '=', rec.requester_id.id)], limit=1
            )
            rec.department = emp.department_id.name if emp.department_id else 'N/A'

    # -------------------------
    # ACTIONS
    # -------------------------
    def action_submit(self):
        for rec in self:
            if not self.env.user.has_group(
                'Stationery_Management.group_stationery_hr'
            ):
                raise UserError("Only HR can submit.")
            if not rec.line_ids:
                raise UserError("Add at least one item.")
            rec.state = 'submitted'

    def action_approve(self):
        for rec in self:
            if not self.env.user.has_group(
                'Stationery_Management.group_stationery_gm'
            ):
                raise UserError("Only GM can approve.")
            rec.write({
                'state': 'approved',
                'approved_by': self.env.user.id,
                'approved_date': fields.Datetime.now(),
            })

    def action_reject(self):
        self.state = 'rejected'

    def action_receive(self):
        for rec in self:
            if rec.state != 'dispatched':
                raise UserError("Must be dispatched first.")
            rec.state = 'received'

    # -------------------------
    # DISPATCH
    # -------------------------
    def action_create_dispatch(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Create Dispatch',
            'res_model': 'stationery.dispatch',
            'view_mode': 'form',
            'context': {
                'default_request_id': self.id,
            }
        }

    # -------------------------
    # SEQUENCE
    # -------------------------
    @api.model
    def create(self, vals):
        if vals.get('name') == 'New':
            vals['name'] = self.env['ir.sequence'].next_by_code(
                'stationery.request'
            )
        return super().create(vals)
