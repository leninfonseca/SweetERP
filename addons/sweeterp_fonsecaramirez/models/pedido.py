from odoo import _, fields, models
from odoo.exceptions import UserError


class Pedido(models.Model):
    _name = 'sweeterp.pedido'
    _description = 'Pedido de SweetERP'
    _rec_name = 'referencia'

    referencia = fields.Char(required=True)
    fecha = fields.Date(required=True, default=fields.Date.today)
    estado = fields.Selection([
        ('borrador', 'Borrador'),
        ('confirmado', 'Confirmado'),
        ('preparado', 'Preparado'),
        ('entregado', 'Entregado'),
    ], required=True, default='borrador')
    producto_id = fields.Many2one('sweeterp.producto', string='Producto principal', required=True, ondelete='restrict')
    empleado_id = fields.Many2one('sweeterp.empleado', string='Empleado responsable', ondelete='set null')

    def confirmar_pedido(self):
        for pedido in self:
            if pedido.estado != 'borrador':
                raise UserError(_('Solo se pueden confirmar pedidos en borrador.'))
            pedido.estado = 'confirmado'

    def preparar_pedido(self):
        for pedido in self:
            if pedido.estado != 'confirmado':
                raise UserError(_('Solo se pueden preparar pedidos confirmados.'))
            pedido.estado = 'preparado'

    def marcar_entregado(self):
        for pedido in self:
            if pedido.estado != 'preparado':
                raise UserError(_('Solo se pueden entregar pedidos preparados.'))
            pedido.estado = 'entregado'
