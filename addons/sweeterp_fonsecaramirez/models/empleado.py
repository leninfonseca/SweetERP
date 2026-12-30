from odoo import fields, models


class Empleado(models.Model):
    _name = 'sweeterp.empleado'
    _description = 'Empleado de la heladería'
    _rec_name = 'nombre'

    nombre = fields.Char(required=True)
    puesto = fields.Selection([
        ('produccion', 'Producción'),
        ('atencion', 'Atención al cliente'),
        ('responsable', 'Responsable'),
    ], required=True, default='atencion')
    fecha_incorporacion = fields.Date(string='Fecha de incorporación', default=fields.Date.today)
    activo = fields.Boolean(default=True)
    pedido_ids = fields.One2many('sweeterp.pedido', 'empleado_id', string='Pedidos asignados')
