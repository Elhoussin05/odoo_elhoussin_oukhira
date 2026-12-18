import logging
from odoo.exceptions import ValidationError
from odoo import models, fields, api


_logger = logging.getLogger(__name__)
#Plato
class Dish (models.Model):
    _name = 'kitchen_elhoussin.dish'
    _description = 'Plato de la carta'

    name = fields.Char(string="Nombre")
    description = fields.Text(string="Descripción")

    #Unico
    _name_unique = models.Constraint(
        'UNIQUE(name)',
        "Ya existe un plato con ese nombre.")

    #Codigo de plato segun la categoria
    code = fields.Char(
        string="Código",
        compute="_compute_code",
        help="Código generado automáticamente a partir del sprint"
    )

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

     #precio con iva
    price_with_vat = fields.Float(

        string ="Precio con IVA",
        compute="_compute_price_with_vat",
        help = "Aqui se muestra ekl precio con iva aplicado"
    )

    discount = fields.Float(
        string = "Descuento (%)",
        help = "Pon el descuento que se aplicara",
    )

    #precio final
    final_price = fields.Float(
        string = "Precio Final",
        compute="_compute_final_price",
        store=True,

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

   
    #***********Campos Computados**************#

    @api.depends('category_id.name')
    def _compute_code(self):
        for dish in self:
            if not dish._origin.id:
                dish.code = False
            elif not dish.category_id:
                dish.code = "PLT_" + str(dish._origin.id)
            else:
                dish.code = dish.category_id.name[:3].upper() + "_" + str(dish._origin.id)
    
    @api.depends('price')
    def _compute_price_with_vat(self):
        for dish in self:
            dish.price_with_vat = dish.price * 1.10

    @api.depends('price','discount')
    def _compute_final_price(self):
        for dish in self:
            if not dish.discount:
                dish.final_price = dish.price_with_vat
            else:
                dish.final_price = dish.price_with_vat * (1 - dish.discount / 100.0)

    #***************Validacónes***************#
    @api.constrains('price')
    def _check_price(self):
        for dish in self:
            if not dish.price > 0:
                raise ValidationError(
                    "El precio del plato debe ser mayor que 0.")

    @api.constrains('preparation_time')
    def _check_preparation_time(self):
        for dish in self:
            if dish.preparation_time and not 1 <= dish.preparation_time <= 240 or dish.preparation_time == 0:
                raise ValidationError(
                    "El tiempo de preparacion tiene que ser entre 1 y 240 min.")

    @api.constrains('discount')
    def _check_discount(self):
        for dish in self:
            if dish.discount and not 0 <= dish.discount <= 100:
                raise ValidationError(
                    "El descuento tiene que ser entre 0 y 100.")


    


