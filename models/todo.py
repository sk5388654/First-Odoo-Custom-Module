from odoo import models, fields, api


class TodoTask(models.Model):
    _name = "todo.task"
    _description = "To-Do Task"
    _rec_name = "sequence"
    _inherit = ["mail.thread", "mail.activity.mixin"]

    name = fields.Char(
        string="Task Name",
        required=True,
        tracking=True,  # track changes
    )

    sequence = fields.Char(
        string="ID",
        readonly=True,
        copy=False,
        default=lambda self: "/",
    )

    description = fields.Text(string="Description", tracking=True)

    project_id = fields.Many2one(
        'todo.project',
        string='Project',
        tracking=True
    )

    is_done = fields.Boolean(
        string="Done?",
        tracking=True
    )

    active = fields.Boolean(
        string="Active",
        default=True
    )

    deadline = fields.Date(
        string="Deadline",
        default=lambda self: fields.Date.context_today(self),
        tracking=True
    )

    status = fields.Selection([
        ('new', 'New'),
        ('in_progress', 'In Progress'),
        ('done', 'Done'),
        ('cancelled', 'Cancelled')
    ], string="Status", default='new', tracking=True)

    priority = fields.Selection([
        ('0', 'Low'),
        ('1', 'Normal'),
        ('2', 'High'),
        ('3', 'Very High')
    ], string="Priority", default='1', tracking=True)

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get('sequence') or vals.get('sequence') == '/':
                vals['sequence'] = self.env['ir.sequence'].next_by_code('todo.task') or '/'
        return super().create(vals_list)



class TodoProject(models.Model):
    _name = "todo.project"
    _description = "To-Do Project"
    _rec_name = "sequence"

    name = fields.Char(string="Project Title", required=True)
    sequence = fields.Char(
        string="ID",
        readonly=True,
        copy=False,
        default=lambda self: "/",
    )
    description = fields.Text(string="Description")

    status = fields.Selection([
        ('new', 'New'),
        ('in_progress', 'In Progress'),
        ('done', 'Done'),
        ('cancelled', 'Cancelled')
    ], string="Status", default='new')

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get('sequence') or vals.get('sequence') == '/':
                vals['sequence'] = self.env['ir.sequence'].next_by_code('todo.project') or '/'
        return super().create(vals_list)