import streamlit as st
import pandas as pd
import plotly.express as px

# Configuración inicial de la página
st.set_page_config(page_title="Dashboard de Futbolistas", page_icon="⚽", layout="wide")

# Título principal
st.title("⚽ Dashboard Interactivo de Futbolistas")
st.markdown("Analiza el rendimiento, características y valor en el mercado de los jugadores.")

# --- BARRA LATERAL (SIDEBAR) ---
st.sidebar.header("📂 Carga de Datos")
st.sidebar.info("Sube los archivos CSV generados desde tu Excel (Hoja1, Hoja2, etc.)")

# Cargador de archivos
uploaded_files = st.sidebar.file_uploader("Sube tus archivos CSV", accept_multiple_files=True, type=['csv'])

# Función para cargar y procesar los datos
@st.cache_data
def load_data(files):
    if not files:
        return pd.DataFrame()

    dfs = []
    for file in files:
        df = pd.read_csv(file)
        # Asegurarnos de que 'Liga' sea tratada como texto/categoría (en la hoja 4 son números)
        if 'Liga' in df.columns:
            df['Liga'] = df['Liga'].astype(str)
            # Reemplazar números por nombres genéricos si viene de la hoja 4
            df['Liga'] = df['Liga'].replace({'1': 'Primera', '2': 'Segunda', '3': 'Tercera'})
        dfs.append(df)

    # Unir todos los archivos subidos y eliminar duplicados basados en 'Id'
    combined_df = pd.concat(dfs, ignore_index=True)
    if 'Id' in combined_df.columns:
        combined_df = combined_df.drop_duplicates(subset='Id')

    return combined_df

# Cargar los datos
df = load_data(uploaded_files)

# --- CUERPO DEL DASHBOARD ---
if df.empty:
    st.warning("👈 Por favor, sube al menos un archivo CSV en el panel lateral izquierdo para visualizar el dashboard.")
else:
    # Filtros interactivos en la barra lateral
    st.sidebar.header("🔍 Filtros")

    # Filtro de Liga
    if 'Liga' in df.columns:
        ligas = df['Liga'].unique()
        ligas_seleccionadas = st.sidebar.multiselect("Selecciona la Liga", options=ligas, default=ligas)
        df = df[df['Liga'].isin(ligas_seleccionadas)]

    # Filtro de Gimnasio y Fuma
    if 'Gimnasio' in df.columns and 'Fuma' in df.columns:
        col_gym, col_fuma = st.sidebar.columns(2)
        gym_filter = st.sidebar.radio("¿Va al Gimnasio?", options=["Todos", "Si", "No"])
        fuma_filter = st.sidebar.radio("¿Fuma?", options=["Todos", "Si", "No"])

        if gym_filter != "Todos":
            df = df[df['Gimnasio'] == gym_filter]
        if fuma_filter != "Todos":
            df = df[df['Fuma'] == fuma_filter]

    # Mostrar métricas principales (KPIs)
    st.markdown("### 📊 Métricas Principales")
    kpi1, kpi2, kpi3, kpi4 = st.columns(4)

    kpi1.metric("Total de Jugadores", len(df))
    if 'Precio' in df.columns:
        precio_promedio = df['Precio'].mean()
        kpi2.metric("Precio Promedio", f"${precio_promedio:,.2f}")
    if 'Horas_Entrenando' in df.columns:
        kpi3.metric("Promedio Hrs Entrenamiento", f"{df['Horas_Entrenando'].mean():.1f} hrs")
    if 'Altura' in df.columns:
        kpi4.metric("Altura Promedio", f"{df['Altura'].mean():.2f} m")

    st.divider()

    # Creación de Gráficos con Plotly Express
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("💰 Precio vs Horas Entrenando")
        if 'Precio' in df.columns and 'Horas_Entrenando' in df.columns:
            # Gráfico de dispersión
            fig_scatter = px.scatter(
                df,
                x="Horas_Entrenando",
                y="Precio",
                color="Liga" if 'Liga' in df.columns else None,
                hover_data=["Nombre", "Juegos"],
                title="Relación entre entrenamiento y valor del jugador"
            )
            st.plotly_chart(fig_scatter, use_container_width=True)

        st.subheader("🏋️‍♂️ Impacto del Nutriólogo en el Precio")
        if 'Nutriólogo' in df.columns and 'Precio' in df.columns:
            # Boxplot para ver la distribución
            fig_box = px.box(
                df,
                x="Nutriólogo",
                y="Precio",
                color="Nutriólogo",
                title="Distribución de Precio con y sin Nutriólogo"
            )
            st.plotly_chart(fig_box, use_container_width=True)

    with col2:
        st.subheader("🏆 Promedio de Precio por Liga")
        if 'Liga' in df.columns and 'Precio' in df.columns:
            # Gráfico de barras agrupado
            df_grouped = df.groupby('Liga')['Precio'].mean().reset_index()
            fig_bar = px.bar(
                df_grouped,
                x='Liga',
                y='Precio',
                color='Liga',
                text_auto='.2s',
                title="Valor promedio en el mercado por Liga"
            )
            st.plotly_chart(fig_bar, use_container_width=True)

        st.subheader("🚬 Hábitos: Proporción de Fumadores")
        if 'Fuma' in df.columns:
            # Gráfico de pastel
            df_fuma = df['Fuma'].value_counts().reset_index()
            df_fuma.columns = ['Estado', 'Cantidad']
            fig_pie = px.pie(
                df_fuma,
                values='Cantidad',
                names='Estado',
                hole=0.4,
                title="Porcentaje de jugadores que fuman",
                color='Estado',
                color_discrete_map={'Si':'#EF553B', 'No':'#00CC96'}
            )
            st.plotly_chart(fig_pie, use_container_width=True)

    st.divider()

    # Tabla de datos crudos interactiva
    st.subheader("📋 Datos Detallados")
    st.dataframe(df.style.format(subset=['Precio'], formatter="${:,.2f}").format(subset=['Altura'], formatter="{:.2f} m"), use_container_width=True)