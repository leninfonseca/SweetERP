# SweetERP

Práctica de Sistemas de Gestión Empresarial de 2.º DAM. Desarrollo de un módulo específico para la gestión de una pastelería artesanal en Odoo 19.

## Entorno de desarrollo

- Odoo 19 Community.
- PostgreSQL 15.
- Docker Compose.
- Directorio de módulos personalizados: `addons/`.

El servicio de Odoo se comunica con PostgreSQL a través de la red interna de Docker. Los datos se conservan en volúmenes separados y la aplicación se expone únicamente en la interfaz local del equipo. Las credenciales se configuran mediante variables de entorno.

## Personalización y modelos

El módulo `sweeterp_fonsecaramirez` se especializa en heladería e incorpora la gestión de empleados, según la asignación individual del proyecto. Sus modelos son Categoría, Producto, Ingrediente, Pedido y Empleado.

- Una categoría contiene varios productos.
- Cada producto pertenece a una categoría y puede utilizar varios ingredientes.
- Cada pedido identifica un producto principal y puede asignarse a un empleado.
- El número de productos de cada categoría se calcula mediante `@api.depends`.

## Funcionalidades

Los cinco modelos disponen de vistas de lista y formulario. Los productos cuentan además con una vista Kanban. Los pedidos siguen los estados borrador, confirmado, preparado y entregado, con botones para avanzar al estado siguiente. Los permisos CRUD se limitan a los usuarios internos de Odoo.

Los datos de demostración incluyen los productos, categorías e ingredientes indicados en el enunciado, un producto de heladería, un empleado ficticio y un pedido de ejemplo.
