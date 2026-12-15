from odoo import models, fields, api
from datetime import timedelta


class Tecnology(models.Model):
    _name = 'tasks_elhoussin.tecnology'
    _description = 'Tecnologias del proyecto'

    name = fields.Char(string="Nombre")
    description = fields.Text(string="Descripción")

    imagen = fields.Image(
        string="Logo",
        max_width=256,
        max_height=256,
        help="Logo de la tecnología"
    )

    task_ids = fields.Many2many(
        'tasks_elhoussin.task',
        string="Tareas",
        help="Tareas en las que se usa esta tecnología"
    )