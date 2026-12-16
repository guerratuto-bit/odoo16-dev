{
        
    'name': "Relojes Biometricos Hikvision",
    'summary': "Modulo para integrar relojes biométricos Hikvision con Odoo",
    'version': '16.0.1.0.0',
    'category': 'Human Resources',
    'depends': ['base'],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
    'data': [
        'security/ir.model.access.csv',
        'views/biometric_device_views.xml',
    ],
}