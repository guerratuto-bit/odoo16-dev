from odoo import api, fields, models
from odoo.exceptions import ValidationError

class BiometricDevice(models.Model):
    _name = 'biometric.device'
    _description = 'Dispositivo Biométrico Hikvision'
    
    name = fields.Char(string='Nombre del Reloj', required=True)
    ip_address = fields.Char(string='Direccion IP', required=True, index=True)
    model_type = fields.Selection([
        ('k1a8503', 'DS-K1A8503'),
        ('k1t8003', 'DS-K1T8003')
    ], string='Modelo', required=True, default='k1a8503')
    branch_name = fields.Char(string='Sucursal')
    is_online = fields.Boolean(string='En línea', default=False)
    install_date = fields.Date(string='Fecha de Instalación')
    notes = fields.Text(string='Observaciones técnicas')
    port = fields.Integer(string='Puerto de conexión', default=8000)
    tag_ids = fields.Many2many('biometric.tag', string='Etiquetas')
    
    
    @api.constrains('port')
    def _check_port (self):
        for record in self:
            if record.port < 1 or record.port > 65535:
                raise ValidationError(
                    'El puerto de conexión debe estar entre 1 y 65535.'
                )
    
    responsible_user_id = fields.Many2one('res.users', string='Responsable técnico')
    log_ids = fields.One2many('biometric.log', 'device_id', string='Marcaciones')
    
    log_count = fields.Integer(string='Cantidad de marcaciones', compute='_compute_log_count')
    @api.depends('log_ids')
    def _compute_log_count(self):
        for record in self:
            record.log_count = len(record.log_ids)
            
    connection_url = fields.Char(string='URL de conexión', compute='_compute_connection_url', store=True)
    @api.depends('ip_address', 'port')
    def _compute_connection_url(self):
        for record in self:
            if record.ip_address and record.port:
                record.connection_url = f'http://{record.ip_address}:{record.port}'
            else:
                record.connection_url = ''
                
    @api.onchange('model_type')
    def _onchange_model_type(self):
        for record in self:
            if record.model_type == 'k1a8503':
                record.port = 8000
            elif record.model_type == 'k1t8003':
                record.port = 8000
                
    @api.onchange('is_online')
    def _onchange_is_online(self):
        for record in self:
            if record.is_online:
                record.notes = 'El dispositivo está en línea.'
            else:
                record.notes = 'El dispositivo está fuera de línea.'
            