from odoo import models, fields, api
from datetime import timedelta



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
    # En la clase Task de models.py
    code = fields.Char(
        string="Código",
        compute="_compute_code",
        help="Código generado automáticamente a partir del sprint"
    )
    #************* Campos Computados**************#
    #def _compute_code(self):
    #    print("-----------------SELF : ",self,flush=True)
     #   for task in self:
    #        if not task.sprint_id:
     #           task.code = "TSK_" + str(task.id)
    #        else:
     #           task.code = task.sprint_id.name.upper() + "_" + str(task.id)

    @api.depends('sprint_id.name')
    def _compute_code(self):
        for task in self:
            if not task._origin.id:
                task.code = False
            elif not task.sprint_id:
                task.code = "TSK_" + str(task._origin.id)
            else:
                task.code = task.sprint_id.name.upper() + "_" + str(task._origin.id)


