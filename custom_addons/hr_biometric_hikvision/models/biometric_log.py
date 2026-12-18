from odoo import api, fields, models
from odoo.exceptions import ValidationError

class BiometricLog(models.Model):
    _name = 'biometric.log'
    _description = 'Registro de Marcacion Biometrica'
    
    device_id = fields.Many2one('biometric.device', string='Reloj Biométrico', required=True, ondelete='cascade')
    employee_code = fields.Char(string='Código de Empleado', required=True)
    punch_time = fields.Datetime(string='Fecha y Hora', required=True, default=fields.Datetime.now)
    punch_type = fields.Selection([
        ('in', 'Entrada'),
        ('out', 'Salida'),
    ], string='Tipo de Marcación', required=True, default='in')
    