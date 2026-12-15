from odoo import models, fields, api

#Categorias
class Category (models.Model):
    _name = 'kitchen_elhoussin.category'
    _description = 'Categoria del plato'


    name = fields.Char(
        string="Nombre",
        required= True,
    )

    dish_ids = fields.One2many(
        'kitchen_elhoussin.dish',
        'category_id',
        string="Platos de la categoria"
    )
