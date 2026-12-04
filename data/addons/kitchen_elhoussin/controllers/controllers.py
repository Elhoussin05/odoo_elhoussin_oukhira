# from odoo import http


# class KitchenElhoussin(http.Controller):
#     @http.route('/kitchen_elhoussin/kitchen_elhoussin', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/kitchen_elhoussin/kitchen_elhoussin/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('kitchen_elhoussin.listing', {
#             'root': '/kitchen_elhoussin/kitchen_elhoussin',
#             'objects': http.request.env['kitchen_elhoussin.kitchen_elhoussin'].search([]),
#         })

#     @http.route('/kitchen_elhoussin/kitchen_elhoussin/objects/<model("kitchen_elhoussin.kitchen_elhoussin"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('kitchen_elhoussin.object', {
#             'object': obj
#         })

