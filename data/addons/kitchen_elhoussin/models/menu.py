import logging
from odoo.exceptions import ValidationError
from odoo import models, fields, api

_logger = logging.getLogger(__name__)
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

    total_price = fields.Float(
        string = "Precio final Menu",
        compute="_compute_menu_final_price",
        store=True,
        help="El precio final del menu"
    )

    #***********Campos Computados**************#

    @api.depends('dish_ids.final_price')
    def _compute_menu_final_price(self):
        for menu in self:
            prices = menu.dish_ids.mapped('final_price')
            menu.total_price = sum(prices)
    
   #***************Validacónes***************#
    @api.constrains('start_date', 'end_date')
    def _check_dates(self):
        for menu in self:
            if menu.end_date and menu.end_date < menu.start_date:
                raise ValidationError(
                    "La fecha de fin del menu no puede ser anterior a la de inicio.")


    @api.constrains('is_active', 'dish_ids')
    def _check_active_menu(self):
        for menu in self:
            if menu.is_active and not menu.dish_ids:
                raise ValidationError(
                        "El menu no puede estar activo si no tiene ningun plato.")

