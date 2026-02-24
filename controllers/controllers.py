# from odoo import http


# class TodoModule(http.Controller):
#     @http.route('/todo_module/todo_module', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/todo_module/todo_module/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('todo_module.listing', {
#             'root': '/todo_module/todo_module',
#             'objects': http.request.env['todo_module.todo_module'].search([]),
#         })

#     @http.route('/todo_module/todo_module/objects/<model("todo_module.todo_module"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('todo_module.object', {
#             'object': obj
#         })

