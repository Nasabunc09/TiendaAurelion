📄 **Tema del proyecto**
--------------- 

Desarrollo de una aplicación interactiva en Python para la gestión y consulta de la documentación de una tienda virtual llamada Tienda Aurelion, vinculada a una base de datos que registra productos, ventas y clientes.

⚙️ **Problema identificado**
--------------- 

La tienda Aurelion cuenta con diversa información sobre sus productos, ventas y clientes distribuida en múltiples fuentes de datos, lo que dificulta su consulta rápida y centralizada.
Los empleados necesitan acceder a documentación técnica o comercial de manera sencilla, sin depender de conocimientos avanzados de bases de datos o navegación entre carpetas.

💡 **Solución propuesta**
--------------- 

Crear un programa interactivo en Python que permita al usuario:

- [x] Acceder a la documentación almacenada de forma estructurada.

- [x] Consultar la base de datos de productos, clientes y ventas.

- [x] Integrar la información con un dashboard en Power BI para visualizar los resultados.

- [x] El sistema ofrecerá un menú interactivo con distintas opciones, manejado desde la terminal.
  
🗃️ **Fuente de datos**
--------------- 

La base de datos utilizada fue la brindada por la cátedra, conteniendo tablas relacionadas con la gestión de una tienda:

- productos

- clientes

- ventas

- detalle ventas

Esta información se usó para construir las consultas y reportes en Python y Power BI.

🧱 **Definición, estructura, tipos y escala de datos**
--------------- 

| Concepto               |Descripción                                                                                                                                         |
| ---------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Fuente**             | Base de datos relacional proporcionada por la cátedra.                                                                                              |
| **Definición**         | Conjunto de tablas interconectadas que registran operaciones comerciales.                                                                           |
| **Estructura**         | Tablas con claves primarias y foráneas, normalizadas hasta 3FN (Tercera Forma Normal).                                                                                     |
| **Tipos de datos**     | Numéricos (precio, cantidad), texto (nombres, categorías), fechas (ventas).                                                                         |
| **Escala de medición** | - Nominal: nombre del producto, categoría<br>- Ordinal: nivel de satisfacción<br>- Intervalo: fechas de compra<br>- Razón: precio, cantidad vendida |

🧩 **Desarrollo del programa**
--------------- 

🔢 Pasos generales

1. Crear el menú principal en Python.

2. Implementar funciones para cada opción del menú.

3. Leer datos desde la base de datos o archivo CSV.

4. Permitir la consulta interactiva de documentación y visualizacion.

5. Validar entradas del usuario y evitar errores de ejecución.

💭 **Pseudocódigo**
---------------
{{img_pseudocódigo}}

🧮 **Diagrama de flujo**
---------------
{{img_flujo}}

🤖 **Sugerencias de Copilot**
---------------

💬 Aceptadas

- Generación automática del menú con while True y input().

- Uso de try/except para manejar errores.

- Formato de impresión con líneas separadoras para mejor legibilidad.

🚫 Descartadas

- Importación de librerías no necesarias (tkinter, flask).

- Uso de bases de datos externas sin conexión local.

- Implementación de clases para una versión simple del programa.

👨‍💻 **Guayerd & IBM Skills Build - Fundamentos en IA 2025: SPRINT 1 - Desarrollado por Nasabun Cyntia**
---------------