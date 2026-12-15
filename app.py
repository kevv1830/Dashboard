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
# CSS PERSONALIZADO (Estilo Bootstrap 5 / Imagen)
# ==========================================
st.markdown("""
<style>
    .stApp {
        background-color: #f8f9fa;
    }
    header[data-testid="stHeader"] {
        display: none;
    }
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
        padding: 20px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.04);
        border: 1px solid #f0f2f5;
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 15px;
    }
    .kpi-info h6 {
        color: #67748e;
        font-size: 13px;
        font-weight: 600;
        margin: 0 0 6px 0;
        font-family: 'Segoe UI', sans-serif;
    }
    .kpi-info h3 {
        color: #344767;
        font-size: 24px;
        font-weight: 700;
        margin: 0 0 8px 0;
        font-family: 'Segoe UI', sans-serif;
    }
    .kpi-info p {
        font-size: 13px;
        margin: 0;
        font-family: 'Segoe UI', sans-serif;
    }
    .kpi-positive { color: #2dce89; font-weight: 700; }
    .kpi-negative { color: #f5365c; font-weight: 700; }
    .kpi-icon {
        background-color: #1a202c;
        color: #ffffff;
        width: 48px;
        height: 48px;
        border-radius: 12px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 20px;
        box-shadow: 0 4px 8px rgba(26, 32, 44, 0.25);
    }
    .page-title {
        font-size: 26px;
        font-weight: 700;
        color: #344767;
        margin-bottom: 0px;
    }
    .page-subtitle {
        font-size: 14px;
        color: #67748e;
        margin-bottom: 20px;
    }
    .breadcrumb {
        font-size: 13px;
        color: #8392ab;
        margin-bottom: 4px;
    }
    /* Estilo tabla tipo Excel financiero */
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
        padding: 10px 8px;
        text-align: center;
        font-weight: 700;
        border: 1px solid #800000;
    }
    .excel-table td {
        padding: 8px;
        border-bottom: 1px solid #f0f2f5;
    }
    .excel-table tr:nth-child(even) {
        background-color: #fafafa;
    }
    .excel-table tr.total-row td {
        font-weight: 800;
        background-color: #f0f2f5;
        border-top: 2px solid #344767;
        border-bottom: 2px solid #344767;
    }
    .up-arrow { color: #2dce89; font-weight: bold; }
</style>
""", unsafe_allow_html=True)

# ==========================================
# DATOS REALES DEL EXCEL (KPIS Toros 15.09.26.xlsx)
# ==========================================

# Tabla 1: Desglose Detallado
data_tabla1 = [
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

# Tabla 2: Agrupado
data_tabla2 = [
    {"Concepto": "Taquilla (Boletomovil)", "Ingreso_2026": 43537, "Ingreso_2025": 24527, "Var_Ingreso": 19010, "Pct_Ingreso": 78, "CM_2026": 42667, "CM_2025": 24037, "Var_CM": 18630, "Pct_CM": 78},
    {"Concepto": "Estacionamiento", "Ingreso_2026": 4266, "Ingreso_2025": 3191, "Var_Ingreso": 1075, "Pct_Ingreso": 34, "CM_2026": 4266, "CM_2025": 3191, "Var_CM": 1075, "Pct_CM": 34},
    {"Concepto": "Tiendas Toroshpp (Estadio)", "Ingreso_2026": 26144, "Ingreso_2025": 17822, "Var_Ingreso": 8322, "Pct_Ingreso": 47, "CM_2026": 13072, "CM_2025": 7664, "Var_CM": 5408, "Pct_CM": 71},
    {"Concepto": "Alimentos", "Ingreso_2026": 22569, "Ingreso_2025": 15283, "Var_Ingreso": 7286, "Pct_Ingreso": 48, "CM_2026": 15436, "CM_2025": 8229, "Var_CM": 7207, "Pct_CM": 88},
    {"Concepto": "Torobar", "Ingreso_2026": 6533, "Ingreso_2025": 4782, "Var_Ingreso": 1751, "Pct_Ingreso": 37, "CM_2026": 4639, "CM_2025": 3252, "Var_CM": 1387, "Pct_CM": 43},
    {"Concepto": "Barras", "Ingreso_2026": 39633, "Ingreso_2025": 25975, "Var_Ingreso": 13658, "Pct_Ingreso": 53, "CM_2026": 27743, "CM_2025": 17663, "Var_CM": 10080, "Pct_CM": 57},
    {"Concepto": "Socios comerciales *", "Ingreso_2026": 0, "Ingreso_2025": 0, "Var_Ingreso": 0, "Pct_Ingreso": 0, "CM_2026": 0, "CM_2025": 0, "Var_CM": 0, "Pct_CM": 0},
]

# Totales oficiales del Excel
TOTAL_ING_2026 = 142682
TOTAL_ING_2025 = 91581
DIF_ING = 51101
PCT_ING = 56

TOTAL_CM_2026 = 107823
TOTAL_CM_2025 = 64036
DIF_CM = 43787
PCT_CM = 68

# ==========================================
# SIDEBAR (Navegación y Filtros)
# ==========================================
with st.sidebar:
    st.markdown("### ⚾ Toros de Tijuana")
    st.caption("KPIs de Ingresos • 15.09.26")
    st.markdown("---")
    
    vista_tabla = st.radio(
        "📋 Estructura de Datos",
        ["Desglose Detallado (Tabla 1)", "Agrupado (Tabla 2)"],
        index=0
    )
    
    metrica_grafico = st.selectbox(
        "📊 Métrica Principal para Gráficos",
        ["Ingreso Total", "Contribución Marginal"]
    )
    
    st.markdown("---")
    df_base = pd.DataFrame(data_tabla1 if "Tabla 1" in vista_tabla else data_tabla2)
    
    conceptos_sel = st.multiselect(
        "🔎 Filtrar Conceptos",
        options=df_base["Concepto"].tolist(),
        default=[c for c in df_base["Concepto"].tolist() if "Socios" not in c]
    )
    
    st.markdown("---")
    st.info("💡 Fuente: `KPIS Toros 15.09.26.xlsx` — Hoja `Para present`")

# Filtrar dataframe
df = df_base[df_base["Concepto"].isin(conceptos_sel)].copy()

# ==========================================
# HEADER PRINCIPAL
# ==========================================
col_h1, col_h2 = st.columns([3, 1])
with col_h1:
    st.markdown('<div class="breadcrumb">Páginas / KPIs Toros / Para presentación</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-title">Dashboard de Ingresos 2026</div>', unsafe_allow_html=True)
    st.markdown('<div class="page-subtitle">Comparativo 2026 vs 2025 de ingresos totales y contribución marginal por concepto (cifras en miles de pesos).</div>', unsafe_allow_html=True)
with col_h2:
    st.text_input("🔍 Buscar concepto...", placeholder="Ej. Taquilla, Barras...")

# ==========================================
# FILA 1: 4 TARJETAS KPI PRINCIPALES
# ==========================================
k1, k2, k3, k4 = st.columns(4)

with k1:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-info">
            <h6>Ingresos Totales (2026)</h6>
            <h3>${TOTAL_ING_2026:,}k</h3>
            <p><span class="kpi-positive">▲ +{PCT_ING}%</span> (+${DIF_ING:,}k vs 2025)</p>
        </div>
        <div class="kpi-icon">💵</div>
    </div>
    """, unsafe_allow_html=True)

with k2:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-info">
            <h6>Cont. Marginal (2026)</h6>
            <h3>${TOTAL_CM_2026:,}k</h3>
            <p><span class="kpi-positive">▲ +{PCT_CM}%</span> (+${DIF_CM:,}k vs 2025)</p>
        </div>
        <div class="kpi-icon">📈</div>
    </div>
    """, unsafe_allow_html=True)

with k3:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-info">
            <h6>Ingresos 2025 (Base)</h6>
            <h3>${TOTAL_ING_2025:,}k</h3>
            <p><span style="color:#67748e;">Referencia año anterior</span></p>
        </div>
        <div class="kpi-icon">🗓️</div>
    </div>
    """, unsafe_allow_html=True)

with k4:
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-info">
            <h6>Cont. Marginal 2025 (Base)</h6>
            <h3>${TOTAL_CM_2025:,}k</h3>
            <p><span style="color:#67748e;">Margen increm. +${DIF_CM:,}k</span></p>
        </div>
        <div class="kpi-icon">🏦</div>
    </div>
    """, unsafe_allow_html=True)

# ==========================================
# FILA 2: GRÁFICOS INTERACTIVOS
# ==========================================
g1, g2, g3 = st.columns([1.3, 1.3, 1])

# --- Gráfico 1: Comparativo 2026 vs 2025 por Concepto ---
with g1:
    with st.container(border=True):
        st.markdown(f"**Comparativo {metrica_grafico}: 2026 vs 2025**")
        st.caption("Selecciona o pasa el cursor para ver montos exactos")
        
        col_26 = "Ingreso_2026" if metrica_grafico == "Ingreso Total" else "CM_2026"
        col_25 = "Ingreso_2025" if metrica_grafico == "Ingreso Total" else "CM_2025"
        
        df_sorted = df.sort_values(by=col_26, ascending=True)
        
        fig1 = go.Figure()
        fig1.add_trace(go.Bar(
            y=df_sorted["Concepto"], x=df_sorted[col_25],
            name='2025', orientation='h',
            marker_color='#cbd5e1',
            hovertemplate='%{y}<br>2025: $%{x:,}k<extra></extra>'
        ))
        fig1.add_trace(go.Bar(
            y=df_sorted["Concepto"], x=df_sorted[col_26],
            name='2026', orientation='h',
            marker_color='#4caf50',
            hovertemplate='%{y}<br>2026: $%{x:,}k<extra></extra>'
        ))
        fig1.update_layout(
            barmode='group',
            height=320,
            margin=dict(l=10, r=10, t=10, b=20),
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            xaxis=dict(gridcolor='#f0f2f5', title="Miles de MXN"),
            yaxis=dict(showgrid=False),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
            font=dict(color='#67748e', size=11)
        )
        st.plotly_chart(fig1, use_container_width=True)

# --- Gráfico 2: Contribución Marginal vs Ingreso ---
with g2:
    with st.container(border=True):
        st.markdown("**Contribución Marginal por Concepto (2026)**")
        st.caption("Participación de la utilidad marginal por área")
        
        df_cm = df[df["CM_2026"] > 0].sort_values(by="CM_2026", ascending=False)
        
        fig2 = go.Figure(data=[
            go.Bar(
                x=df_cm["Concepto"],
                y=df_cm["CM_2026"],
                name="Cont. Marginal 2026",
                marker_color='#2dce89',
                text=df_cm["CM_2026"].apply(lambda x: f"${x:,}k"),
                textposition='auto',
                hovertemplate='<b>%{x}</b><br>CM 2026: $%{y:,}k<extra></extra>'
            )
        ])
        fig2.update_layout(
            height=320,
            margin=dict(l=10, r=10, t=10, b=40),
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            yaxis=dict(gridcolor='#f0f2f5', title="Miles MXN"),
            xaxis=dict(showgrid=False, tickangle=-30),
            font=dict(color='#67748e', size=10)
        )
        st.plotly_chart(fig2, use_container_width=True)

# --- Gráfico 3: Panel "Para presentación" + Variación % ---
with g3:
    with st.container(border=True):
        st.markdown("**Resumen para Presentación**")
        st.caption("Crecimiento porcentual 25 vs 26")
        
        st.markdown(f"""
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
        
        <div style="background-color:#b30000; color:white; border-radius:12px; padding:14px; margin-bottom:14px;">
            <div style="font-size:12px; color:#ffd6d6;">CONT. MARGINAL</div>
            <div style="display:flex; justify-content:space-between; margin-top:6px;">
                <div><b>2026:</b> ${TOTAL_CM_2026:,}</div>
                <div><b>2025:</b> ${TOTAL_CM_2025:,}</div>
            </div>
            <div style="margin-top:6px; font-size:14px; color:#ffffff; font-weight:700;">
                DIF: ${DIF_CM:,} (+{PCT_CM}%) ▲
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Mini gráfico de % de incremento
        df_pct = df.sort_values(by="Pct_Ingreso", ascending=True)
        fig3 = go.Figure(data=[
            go.Scatter(
                x=df_pct["Pct_Ingreso"],
                y=df_pct["Concepto"],
                mode='markers+lines',
                marker=dict(size=8, color='#2dce89'),
                line=dict(color='#4caf50', width=2),
                hovertemplate='%{y}: +%{x}%<extra></extra>'
            )
        ])
        fig3.update_layout(
            height=170,
            margin=dict(l=10, r=10, t=5, b=20),
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            xaxis=dict(gridcolor='#f0f2f5', title="% Var 25 vs 26"),
            yaxis=dict(showgrid=False),
            font=dict(color='#67748e', size=10)
        )
        st.plotly_chart(fig3, use_container_width=True)

# ==========================================
# FILA 3: TABLA DETALLADA ESTILO EXCEL + ÓRDENES
# ==========================================
b1, b2 = st.columns([2.3, 1])

with b1:
    with st.container(border=True):
        st.markdown(f"**Tabla de Datos: {vista_tabla}**")
        st.caption("Cifras en miles de pesos • Hoja `Para present`")
        
        filas_html = ""
        for _, row in df.iterrows():
            filas_html += f"""
            <tr>
                <td><b>{row['Concepto']}</b></td>
                <td style="text-align:right;">{row['Ingreso_2026']:,}</td>
                <td style="text-align:right;">{row['Ingreso_2025']:,}</td>
                <td style="text-align:right;">{row['Var_Ingreso']:,}</td>
                <td style="text-align:center; font-weight:600;">{row['Pct_Ingreso']}%</td>
                <td style="text-align:center;" class="up-arrow">⬆️</td>
                <td style="text-align:right; font-weight:600;">{row['CM_2026']:,}</td>
                <td style="text-align:right;">{row['CM_2025']:,}</td>
                <td style="text-align:right;">{row['Var_CM']:,}</td>
                <td style="text-align:center; font-weight:600;">{row['Pct_CM']}%</td>
                <td style="text-align:center;" class="up-arrow">⬆️</td>
            </tr>
            """
            
        st.markdown(f"""
        <div style="overflow-x:auto;">
        <table class="excel-table">
            <thead>
                <tr>
                    <th rowspan="2">CONCEPTO</th>
                    <th colspan="5">INGRESO</th>
                    <th colspan="5">CONT. MARGINAL</th>
                </tr>
                <tr>
                    <th>2026</th>
                    <th>2025</th>
                    <th>Variación<br>25 VS 26</th>
                    <th>% Var<br>25 VS 26</th>
                    <th>% Var</th>
                    <th>2026</th>
                    <th>2025</th>
                    <th>Variación<br>25 VS 26</th>
                    <th>% Var<br>25 VS 26</th>
                    <th>% Var</th>
                </tr>
            </thead>
            <tbody>
                {filas_html}
                <tr class="total-row">
                    <td>TOTAL GENERAL</td>
                    <td style="text-align:right;">{TOTAL_ING_2026:,}</td>
                    <td style="text-align:right;">{TOTAL_ING_2025:,}</td>
                    <td style="text-align:right;">{DIF_ING:,}</td>
                    <td style="text-align:center;">{PCT_ING}%</td>
                    <td style="text-align:center;" class="up-arrow">⬆️</td>
                    <td style="text-align:right;">{TOTAL_CM_2026:,}</td>
                    <td style="text-align:right;">{TOTAL_CM_2025:,}</td>
                    <td style="text-align:right;">{DIF_CM:,}</td>
                    <td style="text-align:center;">{PCT_CM}%</td>
                    <td style="text-align:center;" class="up-arrow">⬆️</td>
                </tr>
            </tbody>
        </table>
        </div>
        """, unsafe_allow_html=True)

with b2:
    with st.container(border=True):
        st.markdown("**Top Conceptos por Crecimiento**")
        st.caption("Ordenado por % Var 25 vs 26")
        
        df_top = df_base.sort_values(by="Pct_Ingreso", ascending=False).head(5)
        items_html = ""
        for _, r in df_top.iterrows():
            items_html += f"""
            <div style="display:flex; justify-content:space-between; align-items:center; padding:10px 0; border-bottom:1px solid #f0f2f5;">
                <div>
                    <div style="font-weight:600; color:#344767; font-size:13px;">{r['Concepto']}</div>
                    <div style="font-size:11px; color:#8392ab;">Ingreso 2026: ${r['Ingreso_2026']:,}k</div>
                </div>
                <div style="background-color:#e6f4ea; color:#1e8e3e; font-weight:700; padding:4px 8px; border-radius:8px; font-size:12px;">
                    +{r['Pct_Ingreso']}% ▲
                </div>
            </div>
            """
        st.markdown(items_html, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("**Notas del Concentrado**")
        st.caption("• `Taquilla (Boletomovil)` +78% representa el mayor impulso en ingresos.\n• `Barras` aporta $27,743k de contribución marginal (57% var).\n• `Socios comerciales *` sin monto registrado aún.")
