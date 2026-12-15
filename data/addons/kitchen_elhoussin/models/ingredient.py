from odoo import models, fields, api

#Ingredientes
class Ingredient (models.Model):
    _name = 'kitchen_elhoussin.ingredient'
    _description = 'Ingredientes de los platos'

    name = fields.Char(
        string="Nombre",
        required= True,
    )

    description = fields.Text(
        string="Descripción"
    )

    is_allergen = fields.Boolean(
        string = "Alergia",
        help = "Marca si esta Alergico"
    )

    dish_ids  = fields.Many2many(
        'kitchen_elhoussin.dish',
        string="Platos",
        help="Los platos en que esta este ingrediente"
    )
