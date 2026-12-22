import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import base64
import os

st.set_page_config(
    page_title="Toros de Tijuana - Analytics 2026",
    page_icon="↑",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# CARGAR LOGO PNG TRANSPARENTE
# ==========================================
@st.cache_data
def obtener_logo_base64():
    ruta = "logo_toros.png"
    if os.path.exists(ruta):
        with open(ruta, "rb") as f:
            return base64.b64encode(f.read()).decode("utf-8")
    return None

logo_b64 = obtener_logo_base64()

# ==========================================
# CSS GLOBAL: NEGRO/ORO + TODAS LAS TARJETAS CHAMPAGNE
# ==========================================
st.markdown("""
<style>
    .stApp {
        background: radial-gradient(circle at top left, #17130a 0%, #0b0b0b 45%, #060606 100%);
        color: #f5f3eb;
    }
    header[data-testid="stHeader"] {
        background: transparent !important;
        height: 2.2rem;
    }
    [data-testid="stSidebarCollapsedControl"] {
        display: flex !important;
        visibility: visible !important;
        z-index: 999999;
        color: #d4af37 !important;
    }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #12100b 0%, #0c0b08 100%);
        border-right: 1px solid rgba(212, 175, 55, 0.35);
    }

    /* Contenedores principales */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: linear-gradient(180deg, #16140f 0%, #100f0b 100%) !important;
        border-radius: 22px !important;
        border: 1px solid rgba(212, 175, 55, 0.30) !important;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.65) !important;
        padding: 18px !important;
        transition: transform 0.25s ease, border-color 0.25s ease, box-shadow 0.25s ease;
    }
    div[data-testid="stVerticalBlockBorderWrapper"]:hover {
        transform: translateY(-3px);
        border-color: rgba(244, 208, 104, 0.75) !important;
        box-shadow: 0 12px 28px rgba(0, 0, 0, 0.8), 0 0 20px rgba(212, 175, 55, 0.22) !important;
    }

    /* Botón de descarga */
    div.stDownloadButton > button,
    [data-testid="stDownloadButton"] button {
        background: linear-gradient(135deg, #fffdf8 0%, #f7ebd0 60%, #e6cc92 100%) !important;
        color: #141414 !important;
        font-weight: 800 !important;
        font-size: 13px !important;
        padding: 10px 20px !important;
        border-radius: 999px !important;
        border: 1px solid #d4af37 !important;
        box-shadow: 0 4px 14px rgba(0, 0, 0, 0.5), 0 0 14px rgba(212, 175, 55, 0.35) !important;
        transition: transform 0.22s ease, box-shadow 0.22s ease !important;
        width: 100%;
    }
    div.stDownloadButton > button:hover,
    [data-testid="stDownloadButton"] button:hover {
        transform: translateY(-2px) scale(1.02);
        box-shadow: 0 8px 20px rgba(0, 0, 0, 0.7), 0 0 22px rgba(244, 208, 104, 0.65) !important;
        border-color: #ffe699 !important;
    }

    /* TOP BAR */
    .top-left {
        display: flex;
        align-items: center;
        gap: 16px;
    }
    .header-logo {
        height: 74px;
        width: auto;
        object-fit: contain;
        filter: drop-shadow(0 0 12px rgba(212, 175, 55, 0.45));
    }
    .page-title {
        font-size: 28px;
        font-weight: 800;
        color: #ffffff;
        margin: 0;
        letter-spacing: -0.3px;
    }
    .page-subtitle {
        font-size: 13px;
        color: #b0a692;
        margin-top: 3px;
    }

    /* TARJETAS KPI UNIFICADAS EN CHAMPAGNE / MARFIL */
    .stat-card-light {
        background: linear-gradient(135deg, #fffdf8 0%, #f6e7c6 58%, #e2c27e 100%);
        border-radius: 22px;
        padding: 16px 18px 14px 18px;
        border: 1px solid rgba(255, 248, 224, 0.9);
        box-shadow: 0 8px 20px rgba(0, 0, 0, 0.55), inset 0 1px 0 rgba(255, 255, 255, 0.9);
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        min-height: 148px;
        transition: transform 0.26s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.26s ease;
        cursor: pointer;
        position: relative;
        overflow: hidden;
    }
    .stat-card-light:hover {
        transform: translateY(-6px) scale(1.02);
        box-shadow: 0 16px 32px rgba(0, 0, 0, 0.8), 0 0 24px rgba(212, 175, 55, 0.55);
    }
    .stat-top {
        display: flex;
        justify-content: space-between;
        align-items: center;
    }
    .stat-icon-circle {
        width: 34px;
        height: 34px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-weight: 800;
        font-size: 15px;
        background: #141414;
        color: #f4d068;
        border: 1px solid #b8922f;
    }
    .stat-badge-light {
        background: rgba(20, 20, 20, 0.10);
        color: #1c1608;
        font-size: 11px;
        font-weight: 800;
        padding: 3px 9px;
        border-radius: 999px;
    }
    .stat-value-light {
        font-size: 26px;
        font-weight: 900;
        color: #141414;
        margin: 8px 0 2px 0;
        line-height: 1.1;
    }
    .stat-bottom {
        display: flex;
        justify-content: space-between;
        align-items: flex-end;
        gap: 8px;
    }
    .stat-label-light {
        font-size: 12px;
        color: #4a3f2c;
        font-weight: 600;
        line-height: 1.25;
    }

    .section-title {
        font-size: 15px;
        font-weight: 700;
        color: #f4d068;
        margin: 14px 0 8px 0;
        border-left: 3px solid #d4af37;
        padding-left: 8px;
    }

    /* TABLA OBSIDIANA / BRONCE / ORO */
    .obsidian-table-wrap {
        background: linear-gradient(180deg, #1b170f 0%, #120f0a 100%);
        border: 1.5px solid rgba(212, 175, 55, 0.45);
        border-radius: 18px;
        padding: 14px;
        box-shadow: inset 0 1px 0 rgba(255, 240, 190, 0.14), 0 10px 26px rgba(0, 0, 0, 0.7);
        margin-top: 8px;
    }
    .excel-table {
        width: 100%;
        border-collapse: separate;
        border-spacing: 0;
        font-size: 12.5px;
        color: #f5f3eb;
        font-family: 'Segoe UI', sans-serif;
        border-radius: 12px;
        overflow: hidden;
    }
    .excel-table th {
        background: linear-gradient(90deg, #3a2b0d 0%, #261c09 50%, #3a2b0d 100%);
        color: #f4d068;
        padding: 10px 8px;
        text-align: center;
        font-weight: 800;
        border-bottom: 2px solid #d4af37;
        border-right: 1px solid rgba(212, 175, 55, 0.22);
        font-size: 11.5px;
        letter-spacing: 0.5px;
    }
    .excel-table td {
        padding: 9px 8px;
        border-bottom: 1px solid rgba(212, 175, 55, 0.14);
        border-right: 1px solid rgba(212, 175, 55, 0.08);
        color: #ece6d8;
        transition: background-color 0.2s ease;
    }
    .excel-table tbody tr:nth-child(odd) { background-color: rgba(255, 250, 235, 0.02); }
    .excel-table tbody tr:nth-child(even) { background-color: rgba(212, 175, 55, 0.055); }
    .excel-table tbody tr:hover { background-color: rgba(244, 208, 104, 0.16) !important; }
    .excel-table tr.total-row td {
        font-weight: 900;
        background: linear-gradient(90deg, #33270a 0%, #1f1706 50%, #33270a 100%) !important;
        color: #ffd700 !important;
        border-top: 2px solid #d4af37;
        border-bottom: 2px solid #d4af37;
        font-size: 13px;
        padding-top: 11px;
        padding-bottom: 11px;
    }

    .bar-cell {
        display: flex;
        align-items: center;
        gap: 8px;
        justify-content: flex-end;
    }
    .mini-bar-bg {
        width: 58px;
        height: 7px;
        background: rgba(255, 255, 255, 0.10);
        border-radius: 999px;
        overflow: hidden;
        border: 1px solid rgba(212, 175, 55, 0.25);
    }
    .mini-bar-fill {
        height: 100%;
        background: linear-gradient(90deg, #c89b36, #ffe699);
        border-radius: 999px;
    }

    .pill-var {
        display: inline-block;
        background: linear-gradient(135deg, #fff6dc, #e5c878);
        color: #141414;
        border: 1px solid #fff3c4;
        font-weight: 800;
        padding: 2px 9px;
        border-radius: 999px;
        font-size: 11px;
        box-shadow: 0 2px 8px rgba(212, 175, 55, 0.25);
    }
    .up-arrow { color: #f4d068; font-weight: 900; font-size: 15px; }
</style>
""", unsafe_allow_html=True)

# ==========================================
# DATOS EXACTOS DEL EXCEL (INCLUYENDO 2024)
# ==========================================
@st.cache_data
def cargar_datos():
    tabla1 = [
        {"Concepto": "Taquilla (Boleto movil)", "Ingreso_2026": 43537, "Ingreso_2025": 24527, "Var_Ingreso": 19010, "Pct_Ingreso": 78, "CM_2026": 42667, "CM_2025": 24037, "Var_CM": 18630, "Pct_CM": 78, "Ingreso_2024": 16014, "Var_24_26": 27523, "Pct_24_26": 172},
        {"Concepto": "Estacionamiento", "Ingreso_2026": 4266, "Ingreso_2025": 3191, "Var_Ingreso": 1075, "Pct_Ingreso": 34, "CM_2026": 4266, "CM_2025": 3191, "Var_CM": 1075, "Pct_CM": 34, "Ingreso_2024": 3649, "Var_24_26": 616, "Pct_24_26": 17},
        {"Concepto": "Tiendas Toroshop (Estadio)", "Ingreso_2026": 26144, "Ingreso_2025": 17822, "Var_Ingreso": 8322, "Pct_Ingreso": 47, "CM_2026": 13072, "CM_2025": 7664, "Var_CM": 5408, "Pct_CM": 71, "Ingreso_2024": 18919, "Var_24_26": 7225, "Pct_24_26": 38},
        {"Concepto": "Ambulantes", "Ingreso_2026": 1003, "Ingreso_2025": 861, "Var_Ingreso": 142, "Pct_Ingreso": 16, "CM_2026": 1003, "CM_2025": 861, "Var_CM": 142, "Pct_CM": 16, "Ingreso_2024": 745, "Var_24_26": 258, "Pct_24_26": 35},
        {"Concepto": "Locales Propios", "Ingreso_2026": 18288, "Ingreso_2025": 13309, "Var_Ingreso": 4979, "Pct_Ingreso": 37, "CM_2026": 11156, "CM_2025": 6255, "Var_CM": 4901, "Pct_CM": 78, "Ingreso_2024": 14723, "Var_24_26": 3565, "Pct_24_26": 24},
        {"Concepto": "Concesiones (Externos)", "Ingreso_2026": 3278, "Ingreso_2025": 1114, "Var_Ingreso": 2165, "Pct_Ingreso": 194, "CM_2026": 3278, "CM_2025": 1114, "Var_CM": 2165, "Pct_CM": 194, "Ingreso_2024": 1317, "Var_24_26": 1961, "Pct_24_26": 149},
        {"Concepto": "Torobar", "Ingreso_2026": 6533, "Ingreso_2025": 4782, "Var_Ingreso": 1751, "Pct_Ingreso": 37, "CM_2026": 4639, "CM_2025": 3252, "Var_CM": 1387, "Pct_CM": 43, "Ingreso_2024": 6090, "Var_24_26": 444, "Pct_24_26": 7},
        {"Concepto": "Barras", "Ingreso_2026": 39633, "Ingreso_2025": 25975, "Var_Ingreso": 13658, "Pct_Ingreso": 53, "CM_2026": 27743, "CM_2025": 17663, "Var_CM": 10080, "Pct_CM": 57, "Ingreso_2024": 30704, "Var_24_26": 8929, "Pct_24_26": 29},
        {"Concepto": "Socios comerciales *", "Ingreso_2026": 0, "Ingreso_2025": 0, "Var_Ingreso": 0, "Pct_Ingreso": 0, "CM_2026": 0, "CM_2025": 0, "Var_CM": 0, "Pct_CM": 0, "Ingreso_2024": 0, "Var_24_26": 0, "Pct_24_26": 0},
    ]

    tabla2 = [
        {"Concepto": "Taquilla (Boletomovil)", "Ingreso_2026": 43537, "Ingreso_2025": 24527, "Var_Ingreso": 19010, "Pct_Ingreso": 78, "CM_2026": 42667, "CM_2025": 24037, "Var_CM": 18630, "Pct_CM": 78, "Ingreso_2024": 16014, "Var_24_26": 27523, "Pct_24_26": 172},
        {"Concepto": "Estacionamiento", "Ingreso_2026": 4266, "Ingreso_2025": 3191, "Var_Ingreso": 1075, "Pct_Ingreso": 34, "CM_2026": 4266, "CM_2025": 3191, "Var_CM": 1075, "Pct_CM": 34, "Ingreso_2024": 3649, "Var_24_26": 616, "Pct_24_26": 17},
        {"Concepto": "Tiendas Toroshop (Estadio)", "Ingreso_2026": 26144, "Ingreso_2025": 17822, "Var_Ingreso": 8322, "Pct_Ingreso": 47, "CM_2026": 13072, "CM_2025": 7664, "Var_CM": 5408, "Pct_CM": 71, "Ingreso_2024": 18919, "Var_24_26": 7225, "Pct_24_26": 38},
        {"Concepto": "Alimentos", "Ingreso_2026": 22569, "Ingreso_2025": 15283, "Var_Ingreso": 7286, "Pct_Ingreso": 48, "CM_2026": 15436, "CM_2025": 8229, "Var_CM": 7207, "Pct_CM": 88, "Ingreso_2024": 16785, "Var_24_26": 5784, "Pct_24_26": 34},
        {"Concepto": "Torobar", "Ingreso_2026": 6533, "Ingreso_2025": 4782, "Var_Ingreso": 1751, "Pct_Ingreso": 37, "CM_2026": 4639, "CM_2025": 3252, "Var_CM": 1387, "Pct_CM": 43, "Ingreso_2024": 6090, "Var_24_26": 444, "Pct_24_26": 7},
        {"Concepto": "Barras", "Ingreso_2026": 39633, "Ingreso_2025": 25975, "Var_Ingreso": 13658, "Pct_Ingreso": 53, "CM_2026": 27743, "CM_2025": 17663, "Var_CM": 10080, "Pct_CM": 57, "Ingreso_2024": 30704, "Var_24_26": 8929, "Pct_24_26": 29},
        {"Concepto": "Socios comerciales *", "Ingreso_2026": 0, "Ingreso_2025": 0, "Var_Ingreso": 0, "Pct_Ingreso": 0, "CM_2026": 0, "CM_2025": 0, "Var_CM": 0, "Pct_CM": 0, "Ingreso_2024": 0, "Var_24_26": 0, "Pct_24_26": 0},
    ]

    asistencia = {
        "No_Juego": 54,
        "Total_2026": 382405,
        "Total_2025": 245381,
        "Var_Total": 137024,
        "Promedio_2026": 7082,
        "Promedio_2025": 4544,
        "Pct_Var": 56
    }

    ticket_dias = pd.DataFrame([
        {"Dia": "Lunes", "Ticket_Promedio": 0.0, "Ingreso_Dia": 0, "Asistencia_Dia": 0},
        {"Dia": "Martes", "Ticket_Promedio": 239.57, "Ingreso_Dia": 890010, "Asistencia_Dia": 3715},
        {"Dia": "Miércoles", "Ticket_Promedio": 214.78, "Ingreso_Dia": 776691, "Asistencia_Dia": 3616},
        {"Dia": "Jueves", "Ticket_Promedio": 303.85, "Ingreso_Dia": 951824, "Asistencia_Dia": 3133},
        {"Dia": "Viernes", "Ticket_Promedio": 336.77, "Ingreso_Dia": 2441027, "Asistencia_Dia": 7248},
        {"Dia": "Sábado", "Ticket_Promedio": 329.53, "Ingreso_Dia": 2530857, "Asistencia_Dia": 7680},
        {"Dia": "Domingo", "Ticket_Promedio": 261.18, "Ingreso_Dia": 1389556, "Asistencia_Dia": 5320},
    ])

    return pd.DataFrame(tabla1), pd.DataFrame(tabla2), asistencia, ticket_dias

df_t1, df_t2, asis, df_ticket = cargar_datos()

TOTAL_ING_2026, TOTAL_ING_2025, DIF_ING, PCT_ING = 142682, 91581, 51101, 56
TOTAL_ING_2024, DIF_24_26, PCT_24_26 = 92160, 50522, 55
TOTAL_CM_2026, TOTAL_CM_2025, DIF_CM, PCT_CM = 107823, 64036, 43787, 68
COSTO_MERMA = TOTAL_ING_2026 - TOTAL_CM_2026

dias_activos = df_ticket[df_ticket["Ticket_Promedio"] > 0]
TICKET_PROM_GLOBAL = dias_activos["Ticket_Promedio"].mean()
INGRESO_PROM_GLOBAL = dias_activos["Ingreso_Dia"].mean()

# ==========================================
# BARRA LATERAL
# ==========================================
with st.sidebar:
    if logo_b64:
        st.markdown(f'<img src="data:image/png;base64,{logo_b64}" style="height:74px; margin-bottom:4px;">', unsafe_allow_html=True)
    st.markdown("### TOROS DE TIJUANA")
    st.caption("ANALYTICS • JUEGO #54")
    st.markdown("---")
    st.markdown("##### FILTROS DEL TABLERO")

    dia_sel = st.selectbox(
        "Día para Ticket / Ingreso del Día",
        ["Promedio (Mar-Dom)", "Sábado", "Viernes", "Domingo", "Jueves", "Martes", "Miércoles"]
    )

    vista_tabla = st.radio(
        "Estructura de Datos",
        ["Desglose Detallado (Tabla 1)", "Agrupado (Tabla 2)"],
        index=0
    )

    metrica_grafico = st.selectbox(
        "Métrica Principal",
        ["Ingreso Total", "Contribución Marginal"]
    )

    df_base = df_t1 if "Tabla 1" in vista_tabla else df_t2
    conceptos_sel = st.multiselect(
        "Filtrar Conceptos",
        options=df_base["Concepto"].tolist(),
        default=[c for c in df_base["Concepto"].tolist() if "Socios" not in c]
    )

if dia_sel == "Promedio (Mar-Dom)":
    ticket_actual = TICKET_PROM_GLOBAL
    ingreso_actual = INGRESO_PROM_GLOBAL
    asistencia_dia_actual = dias_activos["Asistencia_Dia"].mean()
    etiqueta_dia = "PROMEDIO MAR-DOM"
else:
    row_dia = df_ticket[df_ticket["Dia"] == dia_sel].iloc[0]
    ticket_actual = row_dia["Ticket_Promedio"]
    ingreso_actual = row_dia["Ingreso_Dia"]
    asistencia_dia_actual = row_dia["Asistencia_Dia"]
    etiqueta_dia = f"DÍA {dia_sel.upper()}"

df = df_base[df_base["Concepto"].isin(conceptos_sel)].copy()
df_max = df_base[df_base["Ingreso_2026"] > 0].sort_values("Ingreso_2026", ascending=False).iloc[0]
df_min = df_base[df_base["Ingreso_2025"] > 0].sort_values("Ingreso_2026", ascending=True).iloc[0]

# ==========================================
# ENCABEZADO + BOTÓN DESCARGA
# ==========================================
top_c1, top_c2 = st.columns([3.2, 1])

with top_c1:
    if logo_b64:
        logo_tag = f'<img src="data:image/png;base64,{logo_b64}" class="header-logo" alt="Logo Toros">'
    else:
        logo_tag = '<div style="width:70px; height:74px; border:1px dashed #d4af37; border-radius:14px; display:flex; align-items:center; justify-content:center; color:#c5a059; font-size:11px;">Logo</div>'
    st.html(
        f'<div class="top-left">{logo_tag}'
        f'<div><div class="page-title">Analytics • Ingresos y Operación</div>'
        f'<div class="page-subtitle">Toros de Tijuana — Resumen concreto del Juego #54, ticket promedio, asistencia y margen</div></div></div>'
    )

with top_c2:
    df_export = df_base.copy()
    df_export["Participacion_Ingreso_%"] = (df_export["Ingreso_2026"] / TOTAL_ING_2026 * 100).round(1)
    csv_bytes = df_export.to_csv(index=False).encode("utf-8-sig")

    st.download_button(
        label="↓ Descargar Reporte (CSV)",
        data=csv_bytes,
        file_name=f"Reporte_Toros_Tijuana_{vista_tabla.split()[0]}.csv",
        mime="text/csv",
        use_container_width=True
    )

# ==========================================
# FILA 1: 4 TARJETAS KPI TODAS CHAMPAGNE
# ==========================================
k1, k2, k3, k4 = st.columns(4)

with k1:
    st.html(f"""
    <div class="stat-card-light">
        <div class="stat-top">
            <div class="stat-icon-circle">$</div>
            <div class="stat-badge-light">↑ +{PCT_ING}%</div>
        </div>
        <div class="stat-value-light">${TOTAL_ING_2026:,}k</div>
        <div class="stat-bottom">
            <div class="stat-label-light">Ingresos Totales 2026<br><span style="color:#7a5a14;font-weight:800;">+${DIF_ING:,}k vs 2025</span></div>
            <svg width="82" height="32" viewBox="0 0 82 32">
                <path d="M2 26 Q 18 22, 30 18 T 55 12 T 80 4" fill="none" stroke="#8a5a00" stroke-width="2.5" stroke-linecap="round"/>
                <path d="M2 26 Q 18 22, 30 18 T 55 12 T 80 4 L 80 30 L 2 30 Z" fill="rgba(138,90,0,0.12)"/>
            </svg>
        </div>
    </div>
    """)

with k2:
    st.html(f"""
    <div class="stat-card-light">
        <div class="stat-top">
            <div class="stat-icon-circle">↑</div>
            <div class="stat-badge-light">+{PCT_CM}%</div>
        </div>
        <div class="stat-value-light">${TOTAL_CM_2026:,}k</div>
        <div class="stat-bottom">
            <div class="stat-label-light">Ganancia / Cont. Marginal<br><span style="color:#7a5a14;font-weight:800;">Margen 75.6%</span></div>
            <svg width="82" height="32" viewBox="0 0 82 32">
                <path d="M2 24 Q 20 28, 34 16 T 60 14 T 80 5" fill="none" stroke="#8a5a00" stroke-width="2.5" stroke-linecap="round"/>
                <path d="M2 24 Q 20 28, 34 16 T 60 14 T 80 5 L 80 30 L 2 30 Z" fill="rgba(138,90,0,0.12)"/>
            </svg>
        </div>
    </div>
    """)

with k3:
    st.html(f"""
    <div class="stat-card-light">
        <div class="stat-top">
            <div class="stat-icon-circle">→</div>
            <div class="stat-badge-light">↑ +{asis["Pct_Var"]}%</div>
        </div>
        <div class="stat-value-light">${INGRESO_PROM_GLOBAL:,.0f}</div>
        <div class="stat-bottom">
            <div class="stat-label-light">Ingreso Promedio x Día<br><span style="color:#7a5a14;font-weight:800;">Pico Sáb: $2.53M</span></div>
            <svg width="82" height="32" viewBox="0 0 82 32">
                <path d="M2 24 L 16 18 L 30 22 L 46 10 L 62 14 L 80 4" fill="none" stroke="#8a5a00" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>
            </svg>
        </div>
    </div>
    """)

with k4:
    st.html(f"""
    <div class="stat-card-light">
        <div class="stat-top">
            <div class="stat-icon-circle">■</div>
            <div class="stat-badge-light">+{asis["Pct_Var"]}%</div>
        </div>
        <div class="stat-value-light">{asis["Promedio_2026"]:,} pers.</div>
        <div class="stat-bottom">
            <div class="stat-label-light">Asistencia Promedio (#54)<br><span style="color:#7a5a14;font-weight:800;">Ticket ${ticket_actual:,.2f}</span></div>
            <svg width="82" height="32" viewBox="0 0 82 32">
                <path d="M2 27 Q 18 24, 30 20 T 56 15 T 80 6" fill="none" stroke="#8a5a00" stroke-width="2.5" stroke-linecap="round"/>
                <path d="M2 27 Q 18 24, 30 20 T 56 15 T 80 6 L 80 30 L 2 30 Z" fill="rgba(138,90,0,0.12)"/>
            </svg>
        </div>
    </div>
    """)

# ==========================================
# TARJETA CENTRAL: GRÁFICA CÁPSULA CORREGIDA
# (El tope superior = valor exacto de 2026)
# ==========================================
with st.container(border=True):
    col_title, col_pills = st.columns([2.2, 1.3])
    with col_title:
        st.html(
            f'<div style="font-size:20px; font-weight:800; color:#ffffff;">Ingresos y Crecimiento por Área (Juego #54)</div>'
            f'<div style="font-size:12.5px; color:#b0a692; margin-top:2px;">'
            f'${TOTAL_ING_2026:,}k en 2026 vs ${TOTAL_ING_2025:,}k en 2025 y ${TOTAL_ING_2024:,}k en 2024 (valores exactos de Excel)</div>'
            f'<div style="display:flex; gap:16px; margin-top:8px; font-size:12px; color:#d4c5a3;">'
            f'<span><span style="background:#161410; border:1px solid #d4af37; display:inline-block; width:9px; height:9px; border-radius:50%; margin-right:5px;"></span>Base 2025</span>'
            f'<span><span style="background:#d4af37; display:inline-block; width:9px; height:9px; border-radius:50%; margin-right:5px;"></span>Crecimiento hasta 2026</span>'
            f'</div>'
        )
    with col_pills:
        st.html(
            f'<div style="display:flex; justify-content:flex-end; gap:8px; align-items:center; margin-top:8px;">'
            f'<span style="background:#141414; color:#f4d068; border:1px solid #d4af37; padding:6px 14px; border-radius:999px; font-size:12px; font-weight:700;">{vista_tabla}</span>'
            f'<span style="background:#f7ebd0; color:#141414; padding:6px 14px; border-radius:999px; font-size:12px; font-weight:800;">54 Juegos</span>'
            f'</div>'
        )

    col_26 = "Ingreso_2026" if metrica_grafico == "Ingreso Total" else "CM_2026"
    col_25 = "Ingreso_2025" if metrica_grafico == "Ingreso Total" else "CM_2025"

    df_plot = df[df[col_26] > 0].copy().reset_index(drop=True)
    x_vals = list(range(len(df_plot)))
    labels = [
        c.replace(" (Boleto movil)", "").replace(" (Boletomovil)", "").replace(" (Estadio)", "")
        for c in df_plot["Concepto"]
    ]

    max_val = df_plot[col_26].max() if len(df_plot) else 100
    # Espacio pequeño centrado en la frontera 2025 (no suma al tope de 2026)
    half_gap = max_val * 0.008

    y_base_2025 = (df_plot[col_25] - half_gap).clip(lower=0.5)
    base_crecimiento = df_plot[col_25] + half_gap
    # Altura tal que (base_crecimiento + altura) == valor EXACTO 2026
    h_crecimiento = (df_plot[col_26] - base_crecimiento).clip(lower=0.5)

    fig_capsule = go.Figure()

    # Cápsula inferior: Base 2025
    fig_capsule.add_trace(go.Bar(
        x=x_vals,
        y=y_base_2025,
        base=[0] * len(df_plot),
        width=0.38,
        name="Base 2025",
        marker=dict(
            color="#161410",
            line=dict(color="#d4af37", width=1.2),
            cornerradius=18
        ),
        customdata=df_plot[["Concepto", col_25, col_26, "Var_Ingreso", "Pct_Ingreso"]].values,
        hovertemplate=(
            '<b>%{customdata[0]}</b><br>'
            '2025: $%{customdata[1]:,}k<br>'
            '2026: $%{customdata[2]:,}k<br>'
            'Var: +$%{customdata[3]:,}k (+%{customdata[4]}%)<extra></extra>'
        )
    ))

    # Cápsula superior: Crecimiento 2025 -> 2026 (tope exacto en 2026)
    fig_capsule.add_trace(go.Bar(
        x=x_vals,
        y=h_crecimiento,
        base=base_crecimiento,
        width=0.38,
        name="Crecimiento a 2026",
        marker=dict(
            color="#d4af37",
            pattern=dict(shape="/", fgcolor="#fff3c4", bgcolor="#c89b36", solidity=0.35),
            line=dict(color="#ffe699", width=1.2),
            cornerradius=18
        ),
        text=df_plot[col_26].apply(lambda x: f"${x:,}k"),
        textposition='outside',
        cliponaxis=False,
        textfont=dict(color='#f4d068', size=10.5, weight='bold'),
        customdata=df_plot[["Concepto", col_25, col_26, "Var_Ingreso", "Pct_Ingreso"]].values,
        hovertemplate=(
            '<b>%{customdata[0]}</b><br>'
            '2025: $%{customdata[1]:,}k<br>'
            '2026: $%{customdata[2]:,}k<br>'
            'Var: +$%{customdata[3]:,}k (+%{customdata[4]}%)<extra></extra>'
        )
    ))

    fig_capsule.update_layout(
        barmode='overlay',
        height=345,
        margin=dict(l=20, r=20, t=34, b=45),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        xaxis=dict(tickmode='array', tickvals=x_vals, ticktext=labels, showgrid=False, color='#d4c5a3'),
        yaxis=dict(
            gridcolor='rgba(212, 175, 55, 0.12)',
            title="Miles de MXN",
            color='#b0a692',
            zerolinecolor='rgba(212, 175, 55, 0.35)',
            range=[0, max_val * 1.12]
        ),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0, font=dict(color='#d4c5a3')),
        font=dict(color='#c9c2b2', size=11),
        hoverlabel=dict(bgcolor='#14110a', bordercolor='#d4af37', font=dict(color='#f5f3eb'))
    )
    st.plotly_chart(fig_capsule, use_container_width=True)

# ==========================================
# INDICADORES CONCRETOS (TODOS CHAMPAGNE)
# ==========================================
st.markdown('<div class="section-title">→ Indicadores Concretos del Juego Actual (#54)</div>', unsafe_allow_html=True)
m1, m2, m3, m4, m5 = st.columns(5)

with m1:
    st.html(f'<div class="stat-card-light" style="min-height:102px; padding:14px;"><div style="font-size:10.5px;font-weight:800;color:#7a5a14;">ÁREA QUE MÁS INGRESA</div><div style="font-size:15px;font-weight:900;color:#141414;margin:4px 0;">{df_max["Concepto"]}</div><div style="font-size:12px;color:#4a4030;font-weight:700;">${df_max["Ingreso_2026"]:,}k (+{df_max["Pct_Ingreso"]}%) ↗</div></div>')

with m2:
    st.html(f'<div class="stat-card-light" style="min-height:102px; padding:14px;"><div style="font-size:10.5px;font-weight:800;color:#7a5a14;">ÁREA QUE MENOS INGRESA</div><div style="font-size:15px;font-weight:900;color:#141414;margin:4px 0;">{df_min["Concepto"]}</div><div style="font-size:12px;color:#4a4030;font-weight:700;">${df_min["Ingreso_2026"]:,}k (+{df_min["Pct_Ingreso"]}%) ↘</div></div>')

with m3:
    st.html(f'<div class="stat-card-light" style="min-height:102px; padding:14px;"><div style="font-size:10.5px;font-weight:800;color:#7a5a14;">PÉRDIDAS / COSTO ↓</div><div style="font-size:19px;font-weight:900;color:#141414;margin:4px 0;">${COSTO_MERMA:,}k</div><div style="font-size:11.5px;color:#4a4030;font-weight:700;">Margen costo 24.4%</div></div>')

with m4:
    st.html(f'<div class="stat-card-light" style="min-height:102px; padding:14px;"><div style="font-size:10.5px;font-weight:800;color:#7a5a14;">MANTENER / ESTABILIDAD</div><div style="font-size:19px;font-weight:900;color:#141414;margin:4px 0;">8 de 9 áreas</div><div style="font-size:11.5px;color:#4a4030;font-weight:700;">↑ 100% positivas</div></div>')

with m5:
    st.html(f'<div class="stat-card-light" style="min-height:102px; padding:14px;"><div style="font-size:10.5px;font-weight:800;color:#7a5a14;">INGRESO DEL DÍA ({etiqueta_dia})</div><div style="font-size:18px;font-weight:900;color:#141414;margin:4px 0;">${ingreso_actual:,.0f}</div><div style="font-size:11.5px;color:#4a4030;font-weight:700;">Asistencia: {asistencia_dia_actual:,.0f}</div></div>')

# ==========================================
# GRÁFICAS POR DÍA
# ==========================================
sub1, sub2 = st.columns(2)
with sub1:
    with st.container(border=True):
        st.html('<div style="font-size:16px;font-weight:800;color:#ffffff;">Ingreso Promedio x Día</div><div style="font-size:12px;color:#b0a692;margin-bottom:6px;">Etiqueta superior muestra el Ticket Promedio de cada día</div>')
        df_d = df_ticket[df_ticket["Ingreso_Dia"] > 0]
        colores_d = ['#ffe699' if v == df_d["Ingreso_Dia"].max() else '#d4af37' for v in df_d["Ingreso_Dia"]]
        fig_dia = go.Figure(go.Bar(
            x=df_d["Dia"], y=df_d["Ingreso_Dia"],
            marker=dict(color=colores_d, cornerradius=14, line=dict(color='#fff6d1', width=0.8)),
            text=df_d.apply(lambda r: f"${r['Ingreso_Dia']/1e6:.2f}M<br><span style='font-size:9px;color:#ffe699'>Tick ${r['Ticket_Promedio']:.0f}</span>", axis=1),
            textposition='outside',
            cliponaxis=False,
            textfont=dict(color='#f4d068', size=10),
            hovertemplate='<b>%{x}</b><br>Ingreso: $%{y:,}<extra></extra>'
        ))
        fig_dia.update_layout(
            height=255, margin=dict(l=10, r=10, t=38, b=25),
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(20, 17, 10, 0.55)',
            yaxis=dict(gridcolor='rgba(212, 175, 55, 0.15)', title="MXN", color='#c9c2b2'),
            xaxis=dict(showgrid=False, color='#e8e3d8'),
            font=dict(color='#c9c2b2', size=11)
        )
        st.plotly_chart(fig_dia, use_container_width=True)

with sub2:
    with st.container(border=True):
        st.html('<div style="font-size:16px;font-weight:800;color:#ffffff;">Asistencia Promedio por Día</div><div style="font-size:12px;color:#b0a692;margin-bottom:6px;">Afluencia de aficionados por día de juego</div>')
        df_d = df_ticket[df_ticket["Asistencia_Dia"] > 0]
        colores_a = ['#ffe699' if v == df_d["Asistencia_Dia"].max() else '#c5a059' for v in df_d["Asistencia_Dia"]]
        fig_as = go.Figure(go.Bar(
            x=df_d["Dia"], y=df_d["Asistencia_Dia"],
            marker=dict(color=colores_a, cornerradius=14, line=dict(color='#f4d068', width=0.8)),
            text=df_d["Asistencia_Dia"].apply(lambda x: f"{x:,}"),
            textposition='outside',
            cliponaxis=False,
            textfont=dict(color='#f4d068', size=10),
            hovertemplate='<b>%{x}</b><br>Asistencia: %{y:,}<extra></extra>'
        ))
        fig_as.update_layout(
            height=255, margin=dict(l=10, r=10, t=38, b=25),
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(20, 17, 10, 0.55)',
            yaxis=dict(gridcolor='rgba(212, 175, 55, 0.15)', title="Personas", color='#c9c2b2'),
            xaxis=dict(showgrid=False, color='#e8e3d8'),
            font=dict(color='#c9c2b2', size=11)
        )
        st.plotly_chart(fig_as, use_container_width=True)

# ==========================================
# TABLA DE DESGLOSE A ANCHO COMPLETO (CON 2024)
# ==========================================
with st.container(border=True):
    st.html(
        f'<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;">'
        f'<div><span style="font-size:18px;font-weight:800;color:#ffffff;">{vista_tabla}</span>'
        f'<span style="font-size:12px;color:#b0a692;margin-left:10px;">Cifras en miles de pesos • Juego #54 • Análisis 2024 vs 2025 vs 2026</span></div>'
        f'<span style="font-size:12px;color:#f4d068;background:rgba(212,175,55,0.12);border:1px solid rgba(212,175,55,0.4);padding:4px 12px;border-radius:999px;">Datos validados de Excel</span>'
        f'</div>'
    )

    max_ing = df["Ingreso_2026"].max() if len(df) and df["Ingreso_2026"].max() > 0 else 1
    filas = ""
    for _, row in df.iterrows():
        ancho_barra = min(100, max(0, (row["Ingreso_2026"] / max_ing) * 100))
        filas += (
            f"<tr>"
            f"<td><b>{row['Concepto']}</b></td>"
            f"<td style='text-align:right;font-weight:800;color:#fff;'>${row['Ingreso_2026']:,}k</td>"
            f"<td style='text-align:right;color:#c9c2b2;'>${row['Ingreso_2025']:,}k</td>"
            f"<td style='text-align:right;color:#a39b8b;'>${row['Ingreso_2024']:,}k</td>"
            f"<td><div class='bar-cell'><div class='mini-bar-bg'><div class='mini-bar-fill' style='width:{ancho_barra:.1f}%;'></div></div><span style='font-size:11.5px;color:#f4d068;font-weight:700;'>+${row['Var_Ingreso']:,}k</span></div></td>"
            f"<td style='text-align:center;'><span class='pill-var'>{row['Pct_Ingreso']}%</span></td>"
            f"<td style='text-align:center;color:#f4d068;font-weight:700;'>+{row['Pct_24_26']}%</td>"
            f"<td style='text-align:center;' class='up-arrow'>↑</td>"
            f"<td style='text-align:right;font-weight:800;color:#fff;'>{row['CM_2026']:,}</td>"
            f"<td style='text-align:right;color:#c9c2b2;'>{row['CM_2025']:,}</td>"
            f"<td style='text-align:right;color:#f4d068;font-weight:700;'>{row['Var_CM']:,}</td>"
            f"<td style='text-align:center;'><span class='pill-var'>{row['Pct_CM']}%</span></td>"
            f"</tr>"
        )

    html_tabla = (
        f"<div class='obsidian-table-wrap'><div style='overflow-x:auto;'><table class='excel-table'>"
        f"<thead>"
        f"<tr><th rowspan='2'>CONCEPTO</th><th colspan='6'>INGRESO (MILES MXN)</th><th colspan='4'>CONTRIBUCIÓN MARGINAL</th></tr>"
        f"<tr>"
        f"<th>2026</th><th>2025</th><th>2024</th><th>Var 25 vs 26</th><th>% Var 25-26</th><th>% Var 24-26</th>"
        f"<th>2026</th><th>2025</th><th>Var 25-26</th><th>% Var</th>"
        f"</tr></thead>"
        f"<tbody>{filas}"
        f"<tr class='total-row'>"
        f"<td>TOTAL GENERAL</td>"
        f"<td style='text-align:right;'>${TOTAL_ING_2026:,}k</td>"
        f"<td style='text-align:right;'>${TOTAL_ING_2025:,}k</td>"
        f"<td style='text-align:right;'>${TOTAL_ING_2024:,}k</td>"
        f"<td style='text-align:right;'>+${DIF_ING:,}k</td>"
        f"<td style='text-align:center;'><span class='pill-var'>{PCT_ING}%</span></td>"
        f"<td style='text-align:center;'>+{PCT_24_26}%</td>"
        f"<td style='text-align:right;'>{TOTAL_CM_2026:,}</td>"
        f"<td style='text-align:right;'>{TOTAL_CM_2025:,}</td>"
        f"<td style='text-align:right;'>+{DIF_CM:,}</td>"
        f"<td style='text-align:center;'><span class='pill-var'>{PCT_CM}%</span></td>"
        f"</tr></tbody></table></div></div>"
    )
    st.html(html_tabla)
