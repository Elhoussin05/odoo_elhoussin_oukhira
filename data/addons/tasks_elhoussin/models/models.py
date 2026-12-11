from odoo import models, fields, api


class Task(models.Model):
    _name = 'tasks_elhoussin.task'
    _description = 'Tareas de desarrollo'

    name = fields.Char(string="Nombre")
    description = fields.Text(string="Descripción")

    start_date = fields.Date(
        string = "Fecha de Inicio",
        required= True,
        help = "Introduce aqui la fecha de inicio de la tarea"
    )

    end_date = fields.Date(
        string = "Fecha de fin",
        help = "Introduce aqui la fecha de finalización de la tarea"
    )

    id_done=fields.Boolean(
        string = "Finalización",
        help = "Marca si esta finalizado la tarea"
    )

    proiority = fields.Selection(
        string = "Prioridad",
        selection = [
            ('low','baja'),
            ('Medium','Media'),
            ('high','Alta'),
        ],
        help = "Selecciona la prioridad"
    )

    sprint_id = fields.Many2one(
        'tasks_elhoussin.sprint',
        string="Sprint",
        ondelete='set null',
        help="Sprint al que pertenece esta tarea"
    )

    technology_ids = fields.Many2many(
        'tasks_elhoussin.tecnology',
        string="Tecnologías",
        help="Tecnologías que se usan en esta tarea"
    )


class Sprint(models.Model):
    _name = 'tasks_elhoussin.sprint'
    _description = 'Sprints del proyecto'

    name = fields.Char(string="Nombre")
    description = fields.Text(string="Descripción")

    start_date = fields.Date(
        string = "Fecha de Inicio",
        required= True,
        help = "Introduce aqui la fecha de inicio del sprint"
    )

    end_date = fields.Date(
        string = "Fecha de fin",
        help = "Introduce aqui la fecha de finalización del sprint"
    )

    task_ids = fields.One2many(
        'tasks_elhoussin.task',
        'sprint_id',
        string="Tareas del sprint"
    )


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