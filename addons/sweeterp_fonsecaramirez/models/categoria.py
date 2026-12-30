from odoo import api, fields, models


class Categoria(models.Model):
    _name = 'sweeterp.categoria'
    _description = 'Categoría de productos'
    _rec_name = 'nombre'

    nombre = fields.Char(required=True)
    descripcion = fields.Text()
    activa = fields.Boolean(default=True)
    producto_ids = fields.One2many('sweeterp.producto', 'categoria_id', string='Productos')
    numero_productos = fields.Integer(string='Número de productos', compute='_calcular_numero_productos', store=True)

    @api.depends('producto_ids')
    def _calcular_numero_productos(self):
        for categoria in self:
            categoria.numero_productos = len(categoria.producto_ids)
