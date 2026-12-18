from odoo import api, fields, models

class BiometricTag(models.Model):
    _name = 'biometric.tag'
    _description = 'Etiqueta de Marcacion Biometrica'

    name = fields.Char(string='Nombre', required=True)
    