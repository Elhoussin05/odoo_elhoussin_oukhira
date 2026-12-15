from odoo import models, fields, api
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
