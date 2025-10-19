import streamlit as st
import pandas as pd
from pathlib import Path
import os
import markdown

# --- CONFIGURACIÓN DE LA PÁGINA ---
st.set_page_config(page_title="Tienda Aurelion", page_icon="🛒", layout="wide")

# --- ENCABEZADO PRINCIPAL ---
st.title("🛍️ Tienda Aurelion")
st.markdown("---")

# --- MENÚ DE NAVEGACIÓN ---
menu = st.sidebar.radio(
    "Menú principal",
    ["🏠 Inicio", "📘 Documentación del Proyecto", "📊 Visualización Power BI", "💾 Consultar Bases de Datos", "🚪 Salir"]
)

# --- INICIO ---
if menu == "🏠 Inicio":
    st.header("Bienvenida al Sistema Tienda Aurelion")
    st.markdown("""
    Este sistema fue desarrollado en **Python**, integrando:
    - Integración de documentación técnica en formato **Markdown**, renderizada dinámicamente dentro de la aplicación web mediante Streamlit.
    - Visualización de datos con **Pandas**.
    - Interfaz moderna con **Streamlit**.
    - Dashboard analítico en **Power BI**.
    
    Usa el menú lateral para navegar entre las secciones.
    """)

# --- OPCIÓN 1: DOCUMENTACIÓN ---
elif menu == "📘 Documentación del Proyecto":
    st.header("📘 Documentación del Proyecto")

    base_path = Path(__file__).parent
    md_path = base_path / "Docs" / "documentacion_tienda_aurelion.md"

    # Mapear marcadores a archivos de imagen
    imagenes = {
        "img_pseudocódigo": base_path / "Docs" / "PseudocodigoTA.png",
        "img_flujo": base_path / "Docs" / "DiagramaFlujoTA.png"
    }

    if md_path.exists():
        md_text = md_path.read_text(encoding="utf-8")

        # Separar el MD por los marcadores de imagen
        import re
        pattern = r"(\{\{img_\w+\}\})"
        partes = re.split(pattern, md_text)

        for parte in partes:
            if parte.strip() in [f"{{{{{key}}}}}" for key in imagenes.keys()]:
                key = parte.strip()[2:-2]  # extrae img_pseudo o img_flujo
                img_path = imagenes.get(key)
                if img_path.exists():
                    st.image(str(img_path.resolve()), width=500, caption=key.replace("img_", "").replace("_"," ").title())
                else:
                    st.warning(f"No se encontró la imagen: {img_path}")
            else:
                if parte.strip():
                    st.markdown(parte, unsafe_allow_html=True)
    else:
        st.error("❌ No se encontró el archivo de documentación en la carpeta Docs/.")
# --- OPCIÓN 2: DASHBOARD POWER BI ---
elif menu == "📊 Visualización Power BI":
    st.header("📊 Dashboard Power BI")
    ruta_dashboard = Path("Assets/powerbi.pbix")

    if ruta_dashboard.exists():
        st.info("Haz clic en el botón para abrir el dashboard en Power BI Desktop.")
        if st.button("Abrir Power BI"):
            os.startfile(ruta_dashboard)
    else:
        st.error("No se encontró el archivo .pbix en la carpeta Assets/")

# --- OPCIÓN 3: BASES DE DATOS ---
elif menu == "💾 Consultar Bases de Datos":
    st.header("💾 Consulta de Bases de Datos")
    st.markdown("Carga y visualización de las tablas principales del sistema.")

    try:
        clientes = pd.read_excel("Data/clientes.xlsx")
        productos = pd.read_excel("Data/productos.xlsx")
        ventas = pd.read_excel("Data/ventas.xlsx")
        detalles_ventas = pd.read_excel("Data/detalle_ventas.xlsx")

        tabs = st.tabs(["Clientes", "Productos", "Ventas", "Detalle de Ventas"])
        with tabs[0]:
            st.dataframe(clientes, use_container_width=True)
        with tabs[1]:
            st.dataframe(productos, use_container_width=True)
        with tabs[2]:
            st.dataframe(ventas, use_container_width=True)
        with tabs[3]:
            st.dataframe(detalles_ventas, use_container_width=True)

    except Exception as e:
        st.error(f"Ocurrió un error al cargar las bases de datos: {e}")

# --- Opción 4: Salir ---
elif menu == "🚪 Salir":
    st.warning("Aplicación finalizada. ¡Gracias por utilizar Tienda Aurelion!")