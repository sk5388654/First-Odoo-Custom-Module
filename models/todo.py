from odoo import models, fields, api

class TodoTask(models.Model):
    _name = "todo.task"
    _description = "To-Do Task"

    name = fields.Char(string="Task Name", required=True)
    description = fields.Text(string="Description")
    is_done = fields.Boolean(string="Done?")
    active = fields.Boolean(string="Active", default=True)
    deadline = fields.Date(string="Deadline")
    priority = fields.Selection([
        ('0', 'Low'),
        ('1', 'Normal'),
        ('2', 'High'),
        ( '3', 'Very High')
    ], string="Priority", default='1')

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('name') and not vals['name'].startswith("TODO:"):
                vals['name'] = f"TODO: {vals['name']}"
        return super().create(vals_list)