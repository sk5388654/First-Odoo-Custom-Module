# from odoo import models, fields, api


# class todo_module(models.Model):
#     _name = 'todo_module.todo_module'
#     _description = 'todo_module.todo_module'

#     name = fields.Char()
#     value = fields.Integer()
#     value2 = fields.Float(compute="_value_pc", store=True)
#     description = fields.Text()
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

