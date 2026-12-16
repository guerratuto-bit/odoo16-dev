# Odoo 16 Dev — `hr_biometric_hikvision`

Entorno local de desarrollo en Docker para el módulo personalizado de gestión de relojes biométricos Hikvision en Odoo 16.

## Levantar el entorno
```bash
docker compose up -d
```

## Actualizar el módulo
```bash
docker compose exec web odoo -d odoo16_dev -u hr_biometric_hikvision --stop-after-init --no-http
docker compose restart web
```