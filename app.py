import streamlit as st
import pandas as pd
import plotly.graph_objects as go

# Configuración de página
st.set_page_config(
    page_title="Toros de Tijuana - KPIs de Ingresos 2026",
    page_icon="⚾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# CSS PERSONALIZADO (Estilo Bootstrap 5)
# ==========================================
st.html("""
<style>
    .stApp { background-color: #f8f9fa; }
    header[data-testid="stHeader"] { display: none; }
    [data-testid="stSidebar"] {
        background-color: #ffffff;
        border-right: 1px solid #e9ecef;
    }
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #ffffff !important;
        border-radius: 16px !important;
        border: 1px solid #f0f2f5 !important;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.03) !important;
        padding: 16px !important;
    }
    .kpi-card {
        background-color: #ffffff;
        border-radius: 16px;
        padding: 18px 20px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.04);
        border: 1px solid #f0f2f5;
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 12px;
    }
    .kpi-info h6 {
        color: #67748e;
        font-size: 12px;
        font-weight: 600;
        margin: 0 0 5px 0;
        font-family: 'Segoe UI', sans-serif;
    }
    .kpi-info h3 {
        color: #344767;
        font-size: 22px;
        font-weight: 700;
        margin: 0 0 6px 0;
        font-family: 'Segoe UI', sans-serif;
    }
    .kpi-info p {
        font-size: 12px;
        margin: 0;
        font-family: 'Segoe UI', sans-serif;
    }
    .kpi-positive { color: #2dce89; font-weight: 700; }
    .kpi-negative { color: #f5365c; font-weight: 700; }
    .kpi-icon {
        background-color: #1a202c;
        color: #ffffff;
        width: 44px;
        height: 44px;
        border-radius: 12px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 18px;
        box-shadow: 0 4px 8px rgba(26, 32, 44, 0.25);
        flex-shrink: 0;
    }
    .page-title { font-size: 26px; font-weight: 700; color: #344767; margin-bottom: 0px; }
    .page-subtitle { font-size: 14px; color: #67748e; margin-bottom: 18px; }
    .breadcrumb { font-size: 13px; color: #8392ab; margin-bottom: 4px; }

    /* Tabla estilo Excel */
    .excel-table {
        width: 100%;
        border-collapse: collapse;
        font-size: 13px;
        color: #344767;
        font-family: 'Segoe UI', sans-serif;
    }
    .excel-table th {
        background-color: #b30000;
        color: white;
        padding: 8px 6px;
        text-align: center;
        font-weight: 700;
        border: 1px solid #800000;
        font-size: 12px;
    }
    .excel-table td {
        padding: 7px 6px;
        border-bottom: 1px solid #f0f2f5;
    }
    .excel-table tr:nth-child(even) { background-color: #fafafa; }
    .excel-table tr.total-row td {
        font-weight: 800;
        background-color: #f0f2f5;
        border-top: 2px solid #344767;
        border-bottom: 2px solid #344767;
    }
    .up-arrow { color: #2dce89; font-weight: bold; }
</style>
""")

# ==========================================
# DATOS CON CACHÉ (KPIS Toros 15.09.26.xlsx)
# ==========================================
@st.cache_data
def cargar_datos():
    # Hoja: Para present (Tabla 1 Detallada)
    tabla1 = [
        {"Concepto": "Taquilla (Boleto movil)", "Ingreso_2026": 43537, "Ingreso_2025": 24527, "Var_Ingreso": 19010, "Pct_Ingreso": 78, "CM_2026": 42667, "CM_2025": 24037, "Var_CM": 18630, "Pct_CM": 78},
        {"Concepto": "Estacionamiento", "Ingreso_2026": 4266, "Ingreso_2025": 3191, "Var_Ingreso": 1075, "Pct_Ingreso": 34, "CM_2026": 4266, "CM_2025": 3191, "Var_CM": 1075, "Pct_CM": 34},
        {"Concepto": "Tiendas Toroshpp (Estadio)", "Ingreso_2026": 26144, "Ingreso_2025": 17822, "Var_Ingreso": 8322, "Pct_Ingreso": 47, "CM_2026": 13072, "CM_2025": 7664, "Var_CM": 5408, "Pct_CM": 71},
        {"Concepto": "Ambulantes", "Ingreso_2026": 1003, "Ingreso_2025": 861, "Var_Ingreso": 142, "Pct_Ingreso": 16, "CM_2026": 1003, "CM_2025": 861, "Var_CM": 142, "Pct_CM": 16},
        {"Concepto": "Locales Propios", "Ingreso_2026": 18288, "Ingreso_2025": 13309, "Var_Ingreso": 4979, "Pct_Ingreso": 37, "CM_2026": 11156, "CM_2025": 6255, "Var_CM": 4901, "Pct_CM": 78},
        {"Concepto": "Concesiones (Externos)", "Ingreso_2026": 3278, "Ingreso_2025": 1114, "Var_Ingreso": 2165, "Pct_Ingreso": 194, "CM_2026": 3278, "CM_2025": 1114, "Var_CM": 2165, "Pct_CM": 194},
        {"Concepto": "Torobar", "Ingreso_2026": 6533, "Ingreso_2025": 4782, "Var_Ingreso": 1751, "Pct_Ingreso": 37, "CM_2026": 4639, "CM_2025": 3252, "Var_CM": 1387, "Pct_CM": 43},
        {"Concepto": "Barras", "Ingreso_2026": 39633, "Ingreso_2025": 25975, "Var_Ingreso": 13658, "Pct_Ingreso": 53, "CM_2026": 27743, "CM_2025": 17663, "Var_CM": 10080, "Pct_CM": 57},
        {"Concepto": "Socios comerciales *", "Ingreso_2026": 0, "Ingreso_2025": 0, "Var_Ingreso": 0, "Pct_Ingreso": 0, "CM_2026": 0, "CM_2025": 0, "Var_CM": 0, "Pct_CM": 0},
    ]

    # Hoja: Para present (Tabla 2 Agrupada)
    tabla2 = [
        {"Concepto": "Taquilla (Boletomovil)", "Ingreso_2026": 43537, "Ingreso_2025": 24527, "Var_Ingreso": 19010, "Pct_Ingreso": 78, "CM_2026": 42667, "CM_2025": 24037, "Var_CM": 18630, "Pct_CM": 78},
        {"Concepto": "Estacionamiento", "Ingreso_2026": 4266, "Ingreso_2025": 3191, "Var_Ingreso": 1075, "Pct_Ingreso": 34, "CM_2026": 4266, "CM_2025": 3191, "Var_CM": 1075, "Pct_CM": 34},
        {"Concepto": "Tiendas Toroshpp (Estadio)", "Ingreso_2026": 26144, "Ingreso_2025": 17822, "Var_Ingreso": 8322, "Pct_Ingreso": 47, "CM_2026": 13072, "CM_2025": 7664, "Var_CM": 5408, "Pct_CM": 71},
        {"Concepto": "Alimentos", "Ingreso_2026": 22569, "Ingreso_2025": 15283, "Var_Ingreso": 7286, "Pct_Ingreso": 48, "CM_2026": 15436, "CM_2025": 8229, "Var_CM": 7207, "Pct_CM": 88},
        {"Concepto": "Torobar", "Ingreso_2026": 6533, "Ingreso_2025": 4782, "Var_Ingreso": 1751, "Pct_Ingreso": 37, "CM_2026": 4639, "CM_2025": 3252, "Var_CM": 1387, "Pct_CM": 43},
        {"Concepto": "Barras", "Ingreso_2026": 39633, "Ingreso_2025": 25975, "Var_Ingreso": 13658, "Pct_Ingreso": 53, "CM_2026": 27743, "CM_2025": 17663, "Var_CM": 10080, "Pct_CM": 57},
        {"Concepto": "Socios comerciales *", "Ingreso_2026": 0, "Ingreso_2025": 0, "Var_Ingreso": 0, "Pct_Ingreso": 0, "CM_2026": 0, "CM_2025": 0, "Var_CM": 0, "Pct_CM": 0},
    ]

    # Hoja: Analisis a Juego Actual -> Asistencia 25 vs 26
    asistencia = {
        "No_Juego": 54,
        "Total_2026": 382405,
        "Total_2025": 245381,
        "Var_Total": 137024,
        "Promedio_2026": 7082,
        "Promedio_2025": 4544,
        "Pct_Var": 56
    }

    # Hoja: Analisis a Juego Actual -> Ticket Promedio & Ingreso x Día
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

# Totales oficiales
TOTAL_ING_2026, TOTAL_ING_2025, DIF_ING, PCT_ING = 142682, 91581, 51101, 56
TOTAL_CM_2026, TOTAL_CM_2025, DIF_CM, PCT_CM = 107823, 64036, 43787, 68

# Promedios de días activos (Martes a Domingo)
dias_activos = df_ticket[df_ticket["Ticket_Promedio"] > 0]
TICKET_PROM_GLOBAL = dias_activos["Ticket_Promedio"].mean()
INGRESO_PROM_GLOBAL = dias_activos["Ingreso_Dia"].mean()

# ==========================================
# SIDEBAR (Filtros interactivos)
# ==========================================
with st.sidebar:
    st.markdown("### ⚾ Toros de Tijuana")
    st.caption("KPIs de Ingresos • 15.09.26")
    st.markdown("---")

    dia_sel = st.selectbox(
        "📅 Día para Tarjeta de Ticket / Ingreso",
        ["Promedio (Mar-Dom)", "Sábado", "Viernes", "Domingo", "Jueves", "Martes", "Miércoles"]
    )

    vista_tabla = st.radio(
        "📋 Estructura de Datos",
        ["Desglose Detallado (Tabla 1)", "Agrupado (Tabla 2)"],
        index=0
    )

    metrica_grafico = st.selectbox(
        "📊 Métrica Principal para Gráficos",
        ["Ingreso Total", "Contribución Marginal"]
    )

    df_base = df_t1 if "Tabla 1" in vista_tabla else df_t2
    conceptos_sel = st.multiselect(
        "🔎 Filtrar Conceptos",
        options=df_base["Concepto"].tolist(),
        default=[c for c in df_base["Concepto"].tolist() if "Socios" not in c]
    )

# Valores según el día seleccionado
if dia_sel == "Promedio (Mar-Dom)":
    ticket_actual = TICKET_PROM_GLOBAL
    ingreso_actual = INGRESO_PROM_GLOBAL
    asistencia_dia_actual = dias_activos["Asistencia_Dia"].mean()
    etiqueta_dia = "Promedio Mar-Dom"
else:
    row_dia = df_ticket[df_ticket["Dia"] == dia_sel].iloc[0]
    ticket_actual = row_dia["Ticket_Promedio"]
    ingreso_actual = row_dia["Ingreso_Dia"]
    asistencia_dia_actual = row_dia["Asistencia_Dia"]
    etiqueta_dia = f"Día: {dia_sel}"

# ==========================================
# HEADER PRINCIPAL
# ==========================================
st.html("""
<div class="breadcrumb">Páginas / KPIs Toros / Análisis a Juego Actual</div>
<div class="page-title">Dashboard de Ingresos y Asistencia 2026</div>
<div class="page-subtitle">Comparativo 2026 vs 2025 de ingresos, contribución marginal, asistencia y ticket promedio por día (Juego #54).</div>
""")

# ==========================================
# PARTE SUPERIOR: TARJETAS DE ASISTENCIA, TICKET PROMEDIO E INGRESO DEL DÍA
# ==========================================
st.markdown("##### 📌 Indicadores del Juego Actual (#54) y Ticket Promedio")

t1, t2, t3 = st.columns(3)

with t1:
    st.html(f"""
    <div class="kpi-card">
        <div class="kpi-info">
            <h6>ASISTENCIA PROMEDIO (2026)</h6>
            <h3>{asis['Promedio_2026']:,} aficionados</h3>
            <p><span class="kpi-positive">▲ +{asis['Pct_Var']}%</span> vs {asis['Promedio_2025']:,} (2025) • Total: {asis['Total_2026']:,} en {asis['No_Juego']} juegos</p>
        </div>
        <div class="kpi-icon">👥</div>
    </div>
    """)

with t2:
    st.html(f"""
    <div class="kpi-card">
        <div class="kpi-info">
            <h6>TICKET PROMEDIO ({etiqueta_dia.upper()})</h6>
            <h3>${ticket_actual:,.2f} MXN</h3>
            <p><span class="kpi-positive">▲ Pico Viernes/Sáb:</span> $336.77 / $329.53</p>
        </div>
        <div class="kpi-icon">🧾</div>
    </div>
    """)

with t3:
    st.html(f"""
    <div class="kpi-card">
        <div class="kpi-info">
            <h6>INGRESO DEL DÍA ({etiqueta_dia.upper()})</h6>
            <h3>${ingreso_actual:,.0f} MXN</h3>
            <p><span class="kpi-positive">▲ Asistencia día:</span> {asistencia_dia_actual:,.0f} pers.</p>
        </div>
        <div class="kpi-icon">💵</div>
    </div>
    """)

# ==========================================
# SEGUNDA FILA: KPIs GLOBALES DE INGRESOS Y CONT. MARGINAL
# ==========================================
k1, k2, k3, k4 = st.columns(4)

with k1:
    st.html(f"""
    <div class="kpi-card">
        <div class="kpi-info">
            <h6>INGRESOS TOTALES (2026)</h6>
            <h3>${TOTAL_ING_2026:,}k</h3>
            <p><span class="kpi-positive">▲ +{PCT_ING}%</span> (+${DIF_ING:,}k vs 2025)</p>
        </div>
        <div class="kpi-icon">📊</div>
    </div>
    """)

with k2:
    st.html(f"""
    <div class="kpi-card">
        <div class="kpi-info">
            <h6>CONT. MARGINAL (2026)</h6>
            <h3>${TOTAL_CM_2026:,}k</h3>
            <p><span class="kpi-positive">▲ +{PCT_CM}%</span> (+${DIF_CM:,}k vs 2025)</p>
        </div>
        <div class="kpi-icon">📈</div>
    </div>
    """)

with k3:
    st.html(f"""
    <div class="kpi-card">
        <div class="kpi-info">
            <h6>INGRESOS 2025 (BASE)</h6>
            <h3>${TOTAL_ING_2025:,}k</h3>
            <p><span style="color:#67748e;">Referencia año anterior</span></p>
        </div>
        <div class="kpi-icon">🗓️</div>
    </div>
    """)

with k4:
    st.html(f"""
    <div class="kpi-card">
        <div class="kpi-info">
            <h6>CONT. MARGINAL 2025</h6>
            <h3>${TOTAL_CM_2025:,}k</h3>
            <p><span style="color:#67748e;">Margen increm. +${DIF_CM:,}k</span></p>
        </div>
        <div class="kpi-icon">🏦</div>
    </div>
    """)

# ==========================================
# FILA 3: GRÁFICOS INTERACTIVOS
# ==========================================
g1, g2, g3 = st.columns([1.3, 1.3, 1])

with g1:
    with st.container(border=True):
        st.markdown(f"**Comparativo {metrica_grafico}: 2026 vs 2025**")
        st.caption("Cifras en miles de pesos por concepto")
        df = df_base[df_base["Concepto"].isin(conceptos_sel)].copy()
        col_26 = "Ingreso_2026" if metrica_grafico == "Ingreso Total" else "CM_2026"
        col_25 = "Ingreso_2025" if metrica_grafico == "Ingreso Total" else "CM_2025"
        df_sorted = df.sort_values(by=col_26, ascending=True)

        fig1 = go.Figure()
        fig1.add_trace(go.Bar(y=df_sorted["Concepto"], x=df_sorted[col_25], name='2025', orientation='h', marker_color='#cbd5e1'))
        fig1.add_trace(go.Bar(y=df_sorted["Concepto"], x=df_sorted[col_26], name='2026', orientation='h', marker_color='#4caf50'))
        fig1.update_layout(
            barmode='group', height=310, margin=dict(l=10, r=10, t=25, b=20),
            paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
            xaxis=dict(gridcolor='#f0f2f5', title="Miles de MXN"), yaxis=dict(showgrid=False),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
            font=dict(color='#67748e', size=11)
        )
        st.plotly_chart(fig1, use_container_width=True)

with g2:
    with st.container(border=True):
        st.markdown("**Ingreso Promedio x Día y Ticket Promedio**")
        st.caption("Hoja Análisis a Juego Actual (Lunes a Domingo)")
        df_d = df_ticket[df_ticket["Ingreso_Dia"] > 0]
        fig2 = go.Figure()
        fig2.add_trace(go.Bar(
            x=df_d["Dia"], y=df_d["Ingreso_Dia"], name="Ingreso Promedio ($)",
            marker_color='#4caf50',
            text=df_d["Ingreso_Dia"].apply(lambda x: f"${x/1e6:.2f}M"),
            textposition='auto'
        ))
        fig2.add_trace(go.Scatter(
            x=df_d["Dia"], y=df_d["Ticket_Promedio"] * 5000, name="Ticket Prom. (escala)",
            mode='lines+markers', line=dict(color='#1a202c', width=2, dash='dot')
        ))
        fig2.update_layout(
            height=310, margin=dict(l=10, r=10, t=25, b=30),
            paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
            yaxis=dict(gridcolor='#f0f2f5', title="Ingreso Promedio ($)"),
            xaxis=dict(showgrid=False),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
            font=dict(color='#67748e', size=11)
        )
        st.plotly_chart(fig2, use_container_width=True)

with g3:
    with st.container(border=True):
        st.markdown("**Resumen para Presentación**")
        st.caption("Crecimiento porcentual 25 vs 26")
        st.html(f"""
        <div style="background-color:#1a202c; color:white; border-radius:12px; padding:14px; margin-bottom:10px;">
            <div style="font-size:12px; color:#a0aec0;">INGRESOS</div>
            <div style="display:flex; justify-content:space-between; margin-top:6px;">
                <div><b>2026:</b> ${TOTAL_ING_2026:,}</div>
                <div><b>2025:</b> ${TOTAL_ING_2025:,}</div>
            </div>
            <div style="margin-top:6px; font-size:14px; color:#2dce89; font-weight:700;">
                DIF: ${DIF_ING:,} (+{PCT_ING}%) ▲
            </div>
        </div>
        <div style="background-color:#b30000; color:white; border-radius:12px; padding:14px; margin-bottom:10px;">
            <div style="font-size:12px; color:#ffd6d6;">CONT. MARGINAL</div>
            <div style="display:flex; justify-content:space-between; margin-top:6px;">
                <div><b>2026:</b> ${TOTAL_CM_2026:,}</div>
                <div><b>2025:</b> ${TOTAL_CM_2025:,}</div>
            </div>
            <div style="margin-top:6px; font-size:14px; color:#ffffff; font-weight:700;">
                DIF: ${DIF_CM:,} (+{PCT_CM}%) ▲
            </div>
        </div>
        <div style="background-color:#e6f4ea; color:#1e8e3e; border-radius:12px; padding:12px; border:1px solid #b7ebc6;">
            <div style="font-size:11px; font-weight:700;">ASISTENCIA 25 VS 26 (JUEGO #54)</div>
            <div style="font-size:13px; margin-top:4px; color:#1a202c;">
                Total: <b>{asis['Total_2026']:,}</b> vs {asis['Total_2025']:,} (+{asis['Pct_Var']}%)
            </div>
        </div>
        """)

# ==========================================
# FILA 4: TABLAS (CORREGIDAS CON st.html) Y TICKET POR DÍA
# ==========================================
b1, b2 = st.columns([1.7, 1.3])

with b1:
    with st.container(border=True):
        st.markdown(f"**Tabla de Datos: {vista_tabla}**")
        st.caption("Cifras en miles de pesos • Hoja `Para present`")

        df = df_base[df_base["Concepto"].isin(conceptos_sel)].copy()
        filas_html = ""
        for _, row in df.iterrows():
            filas_html += (
                f"<tr>"
                f"<td><b>{row['Concepto']}</b></td>"
                f"<td style='text-align:right;'>{row['Ingreso_2026']:,}</td>"
                f"<td style='text-align:right;'>{row['Ingreso_2025']:,}</td>"
                f"<td style='text-align:right;'>{row['Var_Ingreso']:,}</td>"
                f"<td style='text-align:center; font-weight:600;'>{row['Pct_Ingreso']}%</td>"
                f"<td style='text-align:center;' class='up-arrow'>⬆️</td>"
                f"<td style='text-align:right; font-weight:600;'>{row['CM_2026']:,}</td>"
                f"<td style='text-align:right;'>{row['CM_2025']:,}</td>"
                f"<td style='text-align:right;'>{row['Var_CM']:,}</td>"
                f"<td style='text-align:center; font-weight:600;'>{row['Pct_CM']}%</td>"
                f"<td style='text-align:center;' class='up-arrow'>⬆️</td>"
                f"</tr>"
            )

        tabla_html = (
            "<div style='overflow-x:auto;'>"
            "<table class='excel-table'>"
            "<thead>"
            "<tr><th rowspan='2'>CONCEPTO</th><th colspan='5'>INGRESO</th><th colspan='5'>CONT. MARGINAL</th></tr>"
            "<tr><th>2026</th><th>2025</th><th>Variación 25 VS 26</th><th>% Var</th><th>Var</th>"
            "<th>2026</th><th>2025</th><th>Variación 25 VS 26</th><th>% Var</th><th>Var</th></tr>"
            "</thead>"
            f"<tbody>{filas_html}"
            "<tr class='total-row'>"
            "<td>TOTAL GENERAL</td>"
            f"<td style='text-align:right;'>{TOTAL_ING_2026:,}</td>"
            f"<td style='text-align:right;'>{TOTAL_ING_2025:,}</td>"
            f"<td style='text-align:right;'>{DIF_ING:,}</td>"
            f"<td style='text-align:center;'>{PCT_ING}%</td>"
            "<td style='text-align:center;' class='up-arrow'>⬆️</td>"
            f"<td style='text-align:right;'>{TOTAL_CM_2026:,}</td>"
            f"<td style='text-align:right;'>{TOTAL_CM_2025:,}</td>"
            f"<td style='text-align:right;'>{DIF_CM:,}</td>"
            f"<td style='text-align:center;'>{PCT_CM}%</td>"
            "<td style='text-align:center;' class='up-arrow'>⬆️</td>"
            "</tr>"
            "</tbody></table></div>"
        )
        st.html(tabla_html)

with b2:
    with st.container(border=True):
        st.markdown("**Detalle por Día: Ticket Promedio y Asistencia**")
        st.caption("Hoja `Analisis a Juego Actual`")

        filas_dias = ""
        for _, r in df_ticket.iterrows():
            t_txt = f"${r['Ticket_Promedio']:,.2f}" if r["Ticket_Promedio"] > 0 else "-"
            i_txt = f"${r['Ingreso_Dia']:,}" if r["Ingreso_Dia"] > 0 else "-"
            a_txt = f"{r['Asistencia_Dia']:,}" if r["Asistencia_Dia"] > 0 else "-"
            filas_dias += (
                f"<tr>"
                f"<td><b>{r['Dia']}</b></td>"
                f"<td style='text-align:right;'>{t_txt}</td>"
                f"<td style='text-align:right;'>{i_txt}</td>"
                f"<td style='text-align:right; font-weight:600;'>{a_txt}</td>"
                f"</tr>"
            )

        tabla_dias_html = (
            "<div style='overflow-x:auto;'>"
            "<table class='excel-table'>"
            "<thead><tr><th>DÍA</th><th>TICKET PROMEDIO</th><th>INGRESO X DÍA</th><th>ASISTENCIA</th></tr></thead>"
            f"<tbody>{filas_dias}</tbody>"
            "</table></div>"
        )
        st.html(tabla_dias_html)
