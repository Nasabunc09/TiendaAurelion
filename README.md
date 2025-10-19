# Tienda Aurelion

Tienda Aurelion es una aplicación de gestión de ventas que permite administrar clientes, productos y ventas, y visualizar dashboards interactivos utilizando Power BI. La aplicación está desarrollada en Python con **Streamlit** para la interfaz web y requiere **Power BI Desktop** para visualizar los informes.

---

## Contenido del proyecto

- **Assets/**: Archivos de Power BI
  - `powerbi.pbix` / `powerbi.pbit`: Dashboards y plantillas de Power BI.
- **Data/**: Archivos de datos en formato Excel
  - `clientes.xlsx`
  - `detalle_ventas.xlsx`
  - `productos.xlsx`
  - `ventas.xlsx`
- **Docs/**: Documentación y diagramas
  - `DiagramaFlujoTA.png`
  - `PseudocodigoTA.png`
  - `documentacion_tienda_aurelion.md`
- `app_tienda_aurelion.py`: Código principal de la aplicación.
- `README.md`: Este archivo.

---

## Requisitos

- Python 3.10+  
- Streamlit (`pip install streamlit`)  
- Pandas (`pip install pandas`)  
- Excel o Power BI Desktop para visualizar los dashboards.

---

## Instalación y ejecución

1. Clonar el repositorio:

```bash
git clone https://github.com/Nasabunc09/TiendaAurelion.git
cd TiendaAurelion
```
2. Descargar carpeta: https://drive.google.com/drive/folders/1ICt0qtdmZJsj_SnWKqiAvLlwoPHly6Fl?usp=drive_link

Instalar dependencias:

```bash
pip install streamlit pandas openpyxl
```
Ejecutar la aplicación con Streamlit:

```bash
streamlit run app_tienda_aurelion.py
```
La aplicación se abrirá en tu navegador predeterminado.

## Uso

- Navega por el menú del lado izquierdo, seleccionando la opción deseada.
  
- Visualiza las bases de datos de clientes, productos, detalle de ventas y ventas dentro de la app Streamlit.

- Carga y visualiza los datos en Power BI, con reportes y gráficos más detallados.