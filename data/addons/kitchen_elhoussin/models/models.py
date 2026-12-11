from odoo import models, fields, api

class Dish (models.Model):
    _name = 'kitchen_elhoussin.dish'
    _description = 'Plato de la carta'

    name = fields.Char(string="Nombre")
    description = fields.Text(string="Descripción")

    price = fields.float(
        string="Precio",
        required= True,
        help = "Introduce el precio del plato"
    )

    preparation_time = fields.Integer(
        string="Tiempo de Preparación",
        help = "Introduce el tiempo de preparación en min"
        
    )

    available = fields.Boolean(
        string = "Disponible",
        default= True ,
        help = "Marca si esta disponible"
    )
#
#     @api.depends('value')
#     def _value_pc(self):
#         for record in self:
#             record.value2 = float(record.value) / 100

