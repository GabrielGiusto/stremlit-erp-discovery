import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as ob

# Configuración inicial
st.set_page_config(page_title="ERP Discovery Analysis", layout="wide")

st.title("🚀 Dashboard de Evaluación ERP")
st.markdown("Este tablero analiza la cobertura de requisitos por módulo funcional.")

# 1. Carga de Archivo
st.sidebar.header("Carga de Datos")
file = st.sidebar.file_uploader("Sube el archivo Excel (ERP Discovery)", type=["xlsx"])

if file:
    # Cargamos todas las pestañas relevantes para un análisis global
    # Nota: El usuario puede seleccionar qué pestaña analizar
    xl = pd.ExcelFile(file)
    sheet_names = xl.sheet_names
    selected_sheet = st.sidebar.selectbox("Selecciona un Módulo/Pestaña:", sheet_names)
    
    df = pd.read_excel(file, sheet_name=selected_sheet)

    # Limpieza rápida (ajustar según los nombres de tus columnas reales)
    # Suponiendo que hay una columna 'Cumplimiento' o 'Prioridad'
    st.subheader(f"Análisis del Módulo: {selected_sheet}")

    # --- MÉTRICAS CLAVE ---
    col1, col2, col3 = st.columns(3)
    total_req = len(df)
    
    with col1:
        st.metric("Total Requisitos", total_req)
    
    # Buscamos columnas de estado (puedes ajustar 'Estado' o 'Cumple' según tu Excel)
    estado_col = [c for c in df.columns if 'estado' in c.lower() or 'cumple' in c.lower()]
    
    if estado_col:
        estado_col = estado_col[0]
        cumplimiento = (df[estado_col].value_創造().get('Sí', 0) / total_req) * 100
        with col2:
            st.metric("% Cumplimiento Estándar", f"{cumplimiento:.1f}%")
        
        # Gráfico de Pastel de Cumplimiento
        with col3:
            fig_pie = px.pie(df, names=estado_col, hole=0.4, title="Distribución de Cumplimiento")
            fig_pie.update_layout(height=300, margin=dict(l=20, r=20, t=30, b=20))
            st.plotly_chart(fig_pie, use_container_width=True)

    # --- VISUALIZACIÓN POR PRIORIDAD ---
    st.markdown("---")
    prioridad_col = [c for c in df.columns if 'prioridad' in c.lower() or 'importancia' in c.lower()]
    
    c1, c2 = st.columns([2, 1])
    
    if prioridad_col:
        prioridad_col = prioridad_col[0]
        with c1:
            st.subheader("Requisitos por Prioridad")
            fig_bar = px.bar(df, x=prioridad_col, color=prioridad_col, 
                             title="Conteo de Requisitos", template="plotly_white")
            st.plotly_chart(fig_bar, use_container_width=True)
        
        with c2:
            st.subheader("Detalle de Filtros")
            filtro_prio = st.multiselect("Filtrar Prioridad:", df[prioridad_col].unique())
            if filtro_prio:
                df_view = df[df[prioridad_col].isin(filtro_prio)]
            else:
                df_view = df
    else:
        df_view = df

    # --- TABLA INTERACTIVA ---
    st.subheader("Lista de Requisitos Filtrados")
    st.dataframe(df_view, use_container_width=True)

    # --- BOTÓN DE DESCARGA ---
    csv = df_view.to_csv(index=False).encode('utf-8')
    st.download_button("Descargar Reporte Filtrado (CSV)", csv, "reporte_erp.csv", "text/csv")

else:
    st.info("👋 Por favor, carga el archivo Excel para visualizar el análisis del ERP.")
    # Imagen de referencia de cómo se verá el gráfico de radar/cumplimiento