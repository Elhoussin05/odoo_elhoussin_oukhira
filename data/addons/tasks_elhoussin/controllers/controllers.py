# from odoo import http


# class TasksElhoussin(http.Controller):
#     @http.route('/tasks_elhoussin/tasks_elhoussin', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/tasks_elhoussin/tasks_elhoussin/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('tasks_elhoussin.listing', {
#             'root': '/tasks_elhoussin/tasks_elhoussin',
#             'objects': http.request.env['tasks_elhoussin.tasks_elhoussin'].search([]),
#         })

#     @http.route('/tasks_elhoussin/tasks_elhoussin/objects/<model("tasks_elhoussin.tasks_elhoussin"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('tasks_elhoussin.object', {
#             'object': obj
#         })

