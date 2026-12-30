from odoo import fields, models


class Producto(models.Model):
    _name = 'sweeterp.producto'
    _description = 'Producto de heladería y repostería'
    _rec_name = 'nombre'

    nombre = fields.Char(required=True)
    precio = fields.Float(required=True)
    stock = fields.Integer()
    disponible = fields.Boolean(default=True)
    fecha_creacion = fields.Date(string='Fecha de creación', default=fields.Date.today)
    categoria_id = fields.Many2one('sweeterp.categoria', string='Categoría', required=True, ondelete='restrict')
    ingrediente_ids = fields.Many2many('sweeterp.ingrediente', string='Ingredientes')
