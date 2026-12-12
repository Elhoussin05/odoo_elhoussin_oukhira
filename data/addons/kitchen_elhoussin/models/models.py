from odoo import models, fields, api
#Plato
class Dish (models.Model):
    _name = 'kitchen_elhoussin.dish'
    _description = 'Plato de la carta'

    name = fields.Char(string="Nombre")
    description = fields.Text(string="Descripción")

    price = fields.Float(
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

    category_id  = fields.Many2one(
        'kitchen_elhoussin.category',
        string="Categoria",
        ondelete='set null',
        help="La categoria del plato"
    )

    menu_ids = fields.Many2many(
        'kitchen_elhoussin.menu',
        string="Menus",
        help="Los menus en que esta este plato"
    )

    ingredient_ids = fields.Many2many(
        'kitchen_elhoussin.ingredient',
        string="Ingredintes",
        help="Los Ingredientes de este plato"
    )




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

#menus
class Menu (models.Model):
    _name = 'kitchen_elhoussin.menu'
    _description = 'Menu de los platos'

    name = fields.Char(
        string="Nombre",
        required= True,
    )

    description = fields.Text(
        string="Descripción"
    )

    menu_type = fields.Selection(
        string = "Tipo",
        selection = [
            ('daily','Diario '),
            ('weekend','Fin de semana'),
            ('tasting','Degustación'),
        ],
        help = "Selecciona el tipo de menu"
    )

    start_date = fields.Date(
        string = "Fecha de Inicio",
        required= True,
        help = "Introduce aqui la fecha de inicio del menu"
    )

    end_date = fields.Date(
        string = "Fecha de fin",
        help = "Introduce aqui la fecha de finalización del menu"
    )

    is_active = fields.Boolean(
        string = "Activo",
        help = "Marca si esta activo"
    )

    dish_ids  = fields.Many2many(
        'kitchen_elhoussin.dish',
        string="Platos",
        help="Los platos que tienen este menu"
    )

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
