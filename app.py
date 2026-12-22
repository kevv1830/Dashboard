import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import base64
import os

st.set_page_config(
    page_title="Toros de Tijuana - KPIs Concretos 2026",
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
# CSS GLOBAL: NEGRO + TARJETAS MARFIL/DORADO + TABLAS ILUMINADAS
# ==========================================
st.markdown("""
<style>
    .stApp {
        background: radial-gradient(circle at top left, #14110a 0%, #0b0b0b 45%, #070707 100%);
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
        background-color: #101010;
        border-right: 1px solid rgba(212, 175, 55, 0.35);
    }

    /* Contenedores de gráficas y tablas */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: linear-gradient(180deg, #16140f 0%, #11100c 100%) !important;
        border-radius: 16px !important;
        border: 1px solid rgba(212, 175, 55, 0.32) !important;
        box-shadow: 0 6px 18px rgba(0, 0, 0, 0.65) !important;
        padding: 16px !important;
        transition: border-color 0.25s ease, box-shadow 0.25s ease;
    }
    div[data-testid="stVerticalBlockBorderWrapper"]:hover {
        border-color: rgba(244, 208, 104, 0.75) !important;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.8), 0 0 18px rgba(212, 175, 55, 0.25) !important;
    }

    /* Encabezado con Logo */
    .header-wrap {
        display: flex;
        align-items: center;
        gap: 18px;
        margin-bottom: 18px;
        padding: 4px 0;
    }
    .header-logo {
        height: 110px;
        width: auto;
        object-fit: contain;
        filter: drop-shadow(0 0 14px rgba(212, 175, 55, 0.45));
        flex-shrink: 0;
    }
    .header-text {
        display: flex;
        flex-direction: column;
        justify-content: center;
    }

    /* TARJETAS KPI: BLANCO-MARFIL / DORADO CHAMPAGNE CON HOVER */
    .kpi-card {
        background: linear-gradient(135deg, #fffdf8 0%, #f7ebd0 55%, #e6cc92 100%);
        border-radius: 16px;
        padding: 16px 18px;
        border: 1px solid rgba(255, 245, 214, 0.9);
        box-shadow: 0 6px 16px rgba(0, 0, 0, 0.55), inset 0 1px 0 rgba(255, 255, 255, 0.85);
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 10px;
        min-height: 108px;
        transition: transform 0.28s cubic-bezier(0.22, 1, 0.36, 1),
                    box-shadow 0.28s ease,
                    border-color 0.28s ease;
        cursor: pointer;
        position: relative;
        overflow: hidden;
    }
    .kpi-card::after {
        content: "";
        position: absolute;
        top: 0; left: -100%;
        width: 60%; height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255,255,255,0.5), transparent);
        transform: skewX(-25deg);
        transition: left 0.5s ease;
        pointer-events: none;
    }
    .kpi-card:hover {
        transform: translateY(-6px) scale(1.035);
        box-shadow: 0 14px 30px rgba(0, 0, 0, 0.78), 0 0 24px rgba(212, 175, 55, 0.55);
        border-color: #ffe58f;
        z-index: 10;
    }
    .kpi-card:hover::after {
        left: 140%;
    }

    .kpi-info h6 {
        color: #7a5a14;
        font-size: 11px;
        font-weight: 800;
        margin: 0 0 4px 0;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        font-family: 'Segoe UI', sans-serif;
    }
    .kpi-info h3 {
        color: #141414;
        font-size: 21px;
        font-weight: 800;
        margin: 0 0 5px 0;
        font-family: 'Segoe UI', sans-serif;
    }
    .kpi-info p {
        font-size: 12px;
        margin: 0;
        color: #4a4030;
        font-family: 'Segoe UI', sans-serif;
        font-weight: 500;
    }
    .kpi-positive { color: #7a5200; font-weight: 800; }
    .kpi-negative { color: #a61e2e; font-weight: 800; }

    .kpi-icon {
        background-color: #121212;
        color: #f4d068;
        border: 1px solid #b8922f;
        width: 44px;
        height: 44px;
        border-radius: 12px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 22px;
        font-weight: 700;
        font-family: 'Segoe UI', Arial, sans-serif;
        flex-shrink: 0;
        box-shadow: 0 4px 10px rgba(0, 0, 0, 0.35);
    }

    .page-title {
        font-size: 26px;
        font-weight: 700;
        color: #ffffff;
        margin: 0;
    }
    .page-subtitle {
        font-size: 13.5px;
        color: #a39b8b;
        margin-top: 4px;
    }
    .breadcrumb {
        font-size: 12px;
        color: #c5a059;
        margin-bottom: 4px;
    }
    .section-title {
        font-size: 15px;
        font-weight: 700;
        color: #f4d068;
        margin: 12px 0 8px 0;
        border-left: 3px solid #d4af37;
        padding-left: 8px;
    }

    /* ==========================================
       HOJA DE TABLA MARFIL / PERGAMINO ILUMINADO
       ========================================== */
    .table-sheet {
        background: linear-gradient(180deg, #fffdf8 0%, #f7eed8 100%);
        padding: 12px;
        border-radius: 14px;
        border: 1.5px solid #d4af37;
        box-shadow: 0 8px 24px rgba(0, 0, 0, 0.65), 0 0 18px rgba(212, 175, 55, 0.25);
        margin-top: 8px;
        transition: box-shadow 0.25s ease, transform 0.25s ease;
    }
    .table-sheet:hover {
        box-shadow: 0 12px 28px rgba(0, 0, 0, 0.75), 0 0 26px rgba(244, 208, 104, 0.45);
        transform: translateY(-2px);
    }

    .excel-table {
        width: 100%;
        border-collapse: separate;
        border-spacing: 0;
        font-size: 12.5px;
        color: #1c1915;
        font-family: 'Segoe UI', sans-serif;
        border-radius: 10px;
        overflow: hidden;
    }
    .excel-table th {
        background: linear-gradient(90deg, #e4c374, #c89b36, #e4c374);
        color: #141414;
        padding: 9px 6px;
        text-align: center;
        font-weight: 800;
        border: 1px solid #b38824;
        font-size: 11.5px;
        letter-spacing: 0.4px;
    }
    .excel-table td {
        padding: 8px 6px;
        border-bottom: 1px solid #e2d3ad;
        color: #1c1915;
        transition: background-color 0.2s ease;
    }
    .excel-table tbody tr:nth-child(odd) {
        background-color: #fffdf8;
    }
    .excel-table tbody tr:nth-child(even) {
        background-color: #f5e9cd;
    }
    .excel-table tbody tr:hover {
        background-color: #ffe8a3 !important;
    }
    .excel-table tr.total-row td {
        font-weight: 800;
        background: #141414 !important;
        color: #ffd700 !important;
        border-top: 2px solid #d4af37;
        border-bottom: 2px solid #d4af37;
        padding-top: 10px;
        padding-bottom: 10px;
    }

    /* Pastillas de % Var y Asistencia: negro con dorado para resaltar en hoja clara */
    .pill-var {
        display: inline-block;
        background: #141414;
        color: #f4d068;
        border: 1px solid #b8922f;
        font-weight: 800;
        padding: 2px 9px;
        border-radius: 999px;
        font-size: 11px;
        box-shadow: 0 2px 6px rgba(0, 0, 0, 0.25);
    }
    .up-arrow {
        color: #8a5a00;
        font-weight: 900;
        font-size: 15px;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# DATOS CON CACHÉ
# ==========================================
@st.cache_data
def cargar_datos():
    tabla1 = [
        {"Concepto": "Taquilla (Boleto movil)", "Ingreso_2026": 43537, "Ingreso_2025": 24527, "Var_Ingreso": 19010, "Pct_Ingreso": 78, "CM_2026": 42667, "CM_2025": 24037, "Var_CM": 18630, "Pct_CM": 78},
        {"Concepto": "Estacionamiento", "Ingreso_2026": 4266, "Ingreso_2025": 3191, "Var_Ingreso": 1075, "Pct_Ingreso": 34, "CM_2026": 4266, "CM_2025": 3191, "Var_CM": 1075, "Pct_CM": 34},
        {"Concepto": "Tiendas Toroshop (Estadio)", "Ingreso_2026": 26144, "Ingreso_2025": 17822, "Var_Ingreso": 8322, "Pct_Ingreso": 47, "CM_2026": 13072, "CM_2025": 7664, "Var_CM": 5408, "Pct_CM": 71},
        {"Concepto": "Ambulantes", "Ingreso_2026": 1003, "Ingreso_2025": 861, "Var_Ingreso": 142, "Pct_Ingreso": 16, "CM_2026": 1003, "CM_2025": 861, "Var_CM": 142, "Pct_CM": 16},
        {"Concepto": "Locales Propios", "Ingreso_2026": 18288, "Ingreso_2025": 13309, "Var_Ingreso": 4979, "Pct_Ingreso": 37, "CM_2026": 11156, "CM_2025": 6255, "Var_CM": 4901, "Pct_CM": 78},
        {"Concepto": "Concesiones (Externos)", "Ingreso_2026": 3278, "Ingreso_2025": 1114, "Var_Ingreso": 2165, "Pct_Ingreso": 194, "CM_2026": 3278, "CM_2025": 1114, "Var_CM": 2165, "Pct_CM": 194},
        {"Concepto": "Torobar", "Ingreso_2026": 6533, "Ingreso_2025": 4782, "Var_Ingreso": 1751, "Pct_Ingreso": 37, "CM_2026": 4639, "CM_2025": 3252, "Var_CM": 1387, "Pct_CM": 43},
        {"Concepto": "Barras", "Ingreso_2026": 39633, "Ingreso_2025": 25975, "Var_Ingreso": 13658, "Pct_Ingreso": 53, "CM_2026": 27743, "CM_2025": 17663, "Var_CM": 10080, "Pct_CM": 57},
        {"Concepto": "Socios comerciales *", "Ingreso_2026": 0, "Ingreso_2025": 0, "Var_Ingreso": 0, "Pct_Ingreso": 0, "CM_2026": 0, "CM_2025": 0, "Var_CM": 0, "Pct_CM": 0},
    ]

    tabla2 = [
        {"Concepto": "Taquilla (Boletomovil)", "Ingreso_2026": 43537, "Ingreso_2025": 24527, "Var_Ingreso": 19010, "Pct_Ingreso": 78, "CM_2026": 42667, "CM_2025": 24037, "Var_CM": 18630, "Pct_CM": 78},
        {"Concepto": "Estacionamiento", "Ingreso_2026": 4266, "Ingreso_2025": 3191, "Var_Ingreso": 1075, "Pct_Ingreso": 34, "CM_2026": 4266, "CM_2025": 3191, "Var_CM": 1075, "Pct_CM": 34},
        {"Concepto": "Tiendas Toroshop (Estadio)", "Ingreso_2026": 26144, "Ingreso_2025": 17822, "Var_Ingreso": 8322, "Pct_Ingreso": 47, "CM_2026": 13072, "CM_2025": 7664, "Var_CM": 5408, "Pct_CM": 71},
        {"Concepto": "Alimentos", "Ingreso_2026": 22569, "Ingreso_2025": 15283, "Var_Ingreso": 7286, "Pct_Ingreso": 48, "CM_2026": 15436, "CM_2025": 8229, "Var_CM": 7207, "Pct_CM": 88},
        {"Concepto": "Torobar", "Ingreso_2026": 6533, "Ingreso_2025": 4782, "Var_Ingreso": 1751, "Pct_Ingreso": 37, "CM_2026": 4639, "CM_2025": 3252, "Var_CM": 1387, "Pct_CM": 43},
        {"Concepto": "Barras", "Ingreso_2026": 39633, "Ingreso_2025": 25975, "Var_Ingreso": 13658, "Pct_Ingreso": 53, "CM_2026": 27743, "CM_2025": 17663, "Var_CM": 10080, "Pct_CM": 57},
        {"Concepto": "Socios comerciales *", "Ingreso_2026": 0, "Ingreso_2025": 0, "Var_Ingreso": 0, "Pct_Ingreso": 0, "CM_2026": 0, "CM_2025": 0, "Var_CM": 0, "Pct_CM": 0},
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
        st.markdown(f'<img src="data:image/png;base64,{logo_b64}" style="height:90px; margin-bottom:8px;">', unsafe_allow_html=True)
    st.markdown("### → TOROS DE TIJUANA")
    st.caption("KPIs Concretos • Juego #54")
    st.markdown("---")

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
        "Métrica Principal para Barras",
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
# ENCABEZADO CON LOGO
# ==========================================
if logo_b64:
    logo_tag = f'<img src="data:image/png;base64,{logo_b64}" class="header-logo" alt="Logo Toros">'
else:
    logo_tag = '<div style="width:90px; height:110px; border:1px dashed #d4af37; border-radius:12px; display:flex; align-items:center; justify-content:center; color:#c5a059; font-size:12px; text-align:center;">Sube<br>logo_toros.png</div>'

st.html(
    f'<div class="header-wrap">'
    f'{logo_tag}'
    f'<div class="header-text">'
    f'<div class="breadcrumb">Toros de Tijuana → Análisis en Actualidad</div>'
    f'<div class="page-title">Dashboard Concreto de Ingresos y Operación 2026</div>'
    f'<div class="page-subtitle">Ganancias, costos, áreas que más y menos ingresan, ticket promedio, asistencia y comparativa por juego.</div>'
    f'</div>'
    f'</div>'
)

# ==========================================
# FILA SUPERIOR (4 TARJETAS MARFIL/DORADO)
# ==========================================
c1, c2, c3, c4 = st.columns(4)

with c1:
    st.html(f'<div class="kpi-card"><div class="kpi-info"><h6>Ganancias ↑ (Cont. Marginal)</h6><h3>${TOTAL_CM_2026:,}k</h3><p><span class="kpi-positive">↑ +{PCT_CM}%</span> (+${DIF_CM:,}k vs 2025)</p></div><div class="kpi-icon">↑</div></div>')

with c2:
    st.html(f'<div class="kpi-card"><div class="kpi-info"><h6>Pérdidas / Costo ↓</h6><h3>${COSTO_MERMA:,}k</h3><p><span class="kpi-positive">↓ Margen costo 24.4%</span> (vs 30.1% en 2025)</p></div><div class="kpi-icon">↓</div></div>')

with c3:
    st.html('<div class="kpi-card"><div class="kpi-info"><h6>Mantener / Estabilidad</h6><h3>8 de 9 áreas</h3><p><span class="kpi-positive">↑ 100% positivas</span> • 0 caídas</p></div><div class="kpi-icon">=</div></div>')

with c4:
    st.html(f'<div class="kpi-card"><div class="kpi-info"><h6>Área que más ingresa</h6><h3>{df_max["Concepto"]}</h3><p><span class="kpi-positive">${df_max["Ingreso_2026"]:,}k (+{df_max["Pct_Ingreso"]}%)</span></p></div><div class="kpi-icon">↗</div></div>')

# ==========================================
# BLOQUE IZQUIERDO + COMPARATIVA CENTRAL
# ==========================================
st.markdown('<div class="section-title">→ Indicadores Concretos del Juego Actual (#54)</div>', unsafe_allow_html=True)
left_col, right_col = st.columns([1.05, 2.25])

with left_col:
    with st.container(border=True):
        st.html(f'<div class="kpi-card"><div class="kpi-info"><h6>Área que menos ingresa</h6><h3>{df_min["Concepto"]}</h3><p>${df_min["Ingreso_2026"]:,}k (+{df_min["Pct_Ingreso"]}%) • Socios: $0</p></div><div class="kpi-icon">↘</div></div>')
        st.html(f'<div class="kpi-card"><div class="kpi-info"><h6>Ingreso Mensual / Promedio</h6><h3>${INGRESO_PROM_GLOBAL:,.0f}</h3><p>Promedio por día activo</p></div><div class="kpi-icon">→</div></div>')
        st.html(f'<div class="kpi-card"><div class="kpi-info"><h6>Ingreso del Día ({etiqueta_dia})</h6><h3>${ingreso_actual:,.0f}</h3><p>Asistencia: {asistencia_dia_actual:,.0f} pers.</p></div><div class="kpi-icon">→</div></div>')
        st.html(f'<div class="kpi-card"><div class="kpi-info"><h6>Ticket Promedio</h6><h3>${ticket_actual:,.2f} MXN</h3><p><span class="kpi-positive">Pico Sáb: $329.53</span></p></div><div class="kpi-icon">$</div></div>')
        st.html(f'<div class="kpi-card"><div class="kpi-info"><h6>Asistencia ({asis["No_Juego"]} Juegos)</h6><h3>{asis["Promedio_2026"]:,} prom.</h3><p><span class="kpi-positive">↑ +{asis["Pct_Var"]}%</span> • Total {asis["Total_2026"]:,}</p></div><div class="kpi-icon">■</div></div>')

with right_col:
    with st.container(border=True):
        st.html(f'<div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px;"><div><span style="font-size:17px; font-weight:700; color:#ffffff;">Comparativa Juego #{asis["No_Juego"]} — 2026 vs 2025 (Base)</span><div style="font-size:12px; color:#c5a059;">Ranking de áreas por ingreso (barra líder en champagne claro)</div></div><div style="background:#121212; color:#f4d068; border:1px solid #d4af37; padding:6px 12px; border-radius:10px; font-weight:700; font-size:13px;"># Juego {asis["No_Juego"]}</div></div>')

        col_26 = "Ingreso_2026" if metrica_grafico == "Ingreso Total" else "CM_2026"
        col_25 = "Ingreso_2025" if metrica_grafico == "Ingreso Total" else "CM_2025"
        df_sorted = df.sort_values(by=col_26, ascending=True)

        max_val = df_sorted[col_26].max() if len(df_sorted) else 0
        colores_26 = ['#ffe699' if v == max_val and v > 0 else '#d4af37' for v in df_sorted[col_26]]

        fig_rank = go.Figure()
        fig_rank.add_trace(go.Bar(
            y=df_sorted["Concepto"], x=df_sorted[col_25], name='2025',
            orientation='h', marker_color='#5b4d35',
            marker_line_color='#9e7f3b', marker_line_width=0.6,
            hovertemplate='%{y}<br>2025: $%{x:,}k<extra></extra>'
        ))
        fig_rank.add_trace(go.Bar(
            y=df_sorted["Concepto"], x=df_sorted[col_26], name='2026',
            orientation='h', marker_color=colores_26,
            marker_line_color='#fff6d1', marker_line_width=0.7,
            text=df_sorted[col_26].apply(lambda x: f"${x:,}k" if x > 0 else ""),
            textposition='outside',
            cliponaxis=False,
            textfont=dict(color='#f4d068', size=10),
            hovertemplate='%{y}<br>2026: $%{x:,}k<extra></extra>'
        ))
        fig_rank.update_layout(
            barmode='group', height=300, margin=dict(l=10, r=55, t=28, b=25),
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(20, 17, 10, 0.55)',
            xaxis=dict(gridcolor='rgba(212, 175, 55, 0.16)', title="Miles de MXN", color='#c9c2b2', showline=True, linecolor='rgba(212,175,55,0.4)'),
            yaxis=dict(showgrid=False, color='#e8e3d8'),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1, font=dict(color='#f4d068')),
            font=dict(color='#c9c2b2', size=11),
            hoverlabel=dict(bgcolor='#14110a', bordercolor='#d4af37', font=dict(color='#f5f3eb'))
        )
        st.plotly_chart(fig_rank, use_container_width=True)

    sub1, sub2 = st.columns(2)
    with sub1:
        with st.container(border=True):
            st.markdown("**Ingreso Promedio x Día (Lun-Dom)**")
            df_d = df_ticket[df_ticket["Ingreso_Dia"] > 0]
            colores_d = ['#ffe699' if v == df_d["Ingreso_Dia"].max() else '#d4af37' for v in df_d["Ingreso_Dia"]]
            fig_dia = go.Figure(go.Bar(
                x=df_d["Dia"], y=df_d["Ingreso_Dia"],
                marker_color=colores_d,
                marker_line_color='#fff6d1', marker_line_width=0.6,
                text=df_d["Ingreso_Dia"].apply(lambda x: f"${x/1e6:.2f}M"),
                textposition='outside',
                cliponaxis=False,
                textfont=dict(color='#f4d068', size=10),
                hovertemplate='<b>%{x}</b><br>Ingreso: $%{y:,}<extra></extra>'
            ))
            fig_dia.update_layout(
                height=235, margin=dict(l=10, r=10, t=22, b=25),
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(20, 17, 10, 0.55)',
                yaxis=dict(gridcolor='rgba(212, 175, 55, 0.15)', title="MXN", color='#c9c2b2'),
                xaxis=dict(showgrid=False, color='#e8e3d8'),
                font=dict(color='#c9c2b2', size=11),
                hoverlabel=dict(bgcolor='#14110a', bordercolor='#d4af37', font=dict(color='#f5f3eb'))
            )
            st.plotly_chart(fig_dia, use_container_width=True)

    with sub2:
        with st.container(border=True):
            st.markdown("**Asistencia Promedio por Día**")
            df_d = df_ticket[df_ticket["Asistencia_Dia"] > 0]
            colores_a = ['#ffe699' if v == df_d["Asistencia_Dia"].max() else '#c5a059' for v in df_d["Asistencia_Dia"]]
            fig_as = go.Figure(go.Bar(
                x=df_d["Dia"], y=df_d["Asistencia_Dia"],
                marker_color=colores_a,
                marker_line_color='#f4d068', marker_line_width=0.6,
                text=df_d["Asistencia_Dia"].apply(lambda x: f"{x:,}"),
                textposition='outside',
                cliponaxis=False,
                textfont=dict(color='#f4d068', size=10),
                hovertemplate='<b>%{x}</b><br>Asistencia: %{y:,}<extra></extra>'
            ))
            fig_as.update_layout(
                height=235, margin=dict(l=10, r=10, t=22, b=25),
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(20, 17, 10, 0.55)',
                yaxis=dict(gridcolor='rgba(212, 175, 55, 0.15)', title="Personas", color='#c9c2b2'),
                xaxis=dict(showgrid=False, color='#e8e3d8'),
                font=dict(color='#c9c2b2', size=11),
                hoverlabel=dict(bgcolor='#14110a', bordercolor='#d4af37', font=dict(color='#f5f3eb'))
            )
            st.plotly_chart(fig_as, use_container_width=True)

# ==========================================
# SECCIÓN INFERIOR: TABLAS EN HOJA MARFIL
# ==========================================
b1, b2 = st.columns([1.7, 1.3])

with b1:
    with st.container(border=True):
        st.markdown(f"**Tabla de Datos: {vista_tabla}**")
        st.caption("Cifras en miles de pesos • Hoja Para present")
        filas = ""
        for _, row in df.iterrows():
            filas += (
                f"<tr>"
                f"<td><b>{row['Concepto']}</b></td>"
                f"<td style='text-align:right;'>{row['Ingreso_2026']:,}</td>"
                f"<td style='text-align:right;'>{row['Ingreso_2025']:,}</td>"
                f"<td style='text-align:right;'>{row['Var_Ingreso']:,}</td>"
                f"<td style='text-align:center;'><span class='pill-var'>{row['Pct_Ingreso']}%</span></td>"
                f"<td style='text-align:center;' class='up-arrow'>↑</td>"
                f"<td style='text-align:right;font-weight:700;'>{row['CM_2026']:,}</td>"
                f"<td style='text-align:right;'>{row['CM_2025']:,}</td>"
                f"<td style='text-align:right;'>{row['Var_CM']:,}</td>"
                f"<td style='text-align:center;'><span class='pill-var'>{row['Pct_CM']}%</span></td>"
                f"<td style='text-align:center;' class='up-arrow'>↑</td>"
                f"</tr>"
            )
        html_tabla = (
            f"<div class='table-sheet'><div style='overflow-x:auto;'><table class='excel-table'>"
            f"<thead><tr><th rowspan='2'>CONCEPTO</th><th colspan='5'>INGRESO</th><th colspan='5'>CONT. MARGINAL</th></tr>"
            f"<tr><th>2026</th><th>2025</th><th>Var 25 VS 26</th><th>% Var</th><th>Tend.</th><th>2026</th><th>2025</th><th>Var 25 VS 26</th><th>% Var</th><th>Tend.</th></tr></thead>"
            f"<tbody>{filas}<tr class='total-row'><td>TOTAL GENERAL</td>"
            f"<td style='text-align:right;'>{TOTAL_ING_2026:,}</td><td style='text-align:right;'>{TOTAL_ING_2025:,}</td>"
            f"<td style='text-align:right;'>{DIF_ING:,}</td><td style='text-align:center;'><span class='pill-var'>{PCT_ING}%</span></td>"
            f"<td style='text-align:center;' class='up-arrow' style='color:#ffd700;'>↑</td><td style='text-align:right;'>{TOTAL_CM_2026:,}</td>"
            f"<td style='text-align:right;'>{TOTAL_CM_2025:,}</td><td style='text-align:right;'>{DIF_CM:,}</td>"
            f"<td style='text-align:center;'><span class='pill-var'>{PCT_CM}%</span></td><td style='text-align:center;' class='up-arrow' style='color:#ffd700;'>↑</td></tr></tbody></table></div></div>"
        )
        st.html(html_tabla)

with b2:
    with st.container(border=True):
        st.markdown("**Detalle por Día: Ticket Promedio y Asistencia**")
        st.caption("Hoja Analisis a Juego Actual")
        filas_d = ""
        for _, r in df_ticket.iterrows():
            t_txt = f"${r['Ticket_Promedio']:,.2f}" if r["Ticket_Promedio"] > 0 else "-"
            i_txt = f"${r['Ingreso_Dia']:,}" if r["Ingreso_Dia"] > 0 else "-"
            a_txt = f"<span class='pill-var'>{r['Asistencia_Dia']:,}</span>" if r["Asistencia_Dia"] > 0 else "-"
            filas_d += f"<tr><td><b>{r['Dia']}</b></td><td style='text-align:right;'>{t_txt}</td><td style='text-align:right;'>{i_txt}</td><td style='text-align:right;'>{a_txt}</td></tr>"
        html_dias = f"<div class='table-sheet'><div style='overflow-x:auto;'><table class='excel-table'><thead><tr><th>DÍA</th><th>TICKET PROMEDIO</th><th>INGRESO X DÍA</th><th>ASISTENCIA</th></tr></thead><tbody>{filas_d}</tbody></table></div></div>"
        st.html(html_dias)
