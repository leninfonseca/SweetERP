# SweetERP

Práctica de Sistemas de Gestión Empresarial de 2.º DAM. Desarrollo de un módulo específico para la gestión de una pastelería artesanal en Odoo 19.

## Entorno de desarrollo

- Odoo 19 Community.
- PostgreSQL 15.
- Docker Compose.
- Directorio de módulos personalizados: `addons/`.

El servicio de Odoo se comunica con PostgreSQL a través de la red interna de Docker. Los datos se conservan en volúmenes separados y la aplicación se expone únicamente en la interfaz local del equipo. Las credenciales se configuran mediante variables de entorno.
