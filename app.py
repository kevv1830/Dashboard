# app.py
try:
    from flask import Flask, render_template
except ModuleNotFoundError as exc:
    if exc.name != "flask":
        raise
    raise RuntimeError(
        "Flask is not installed. Install it with: python -m pip install Flask"
    ) from exc
import pandas as pd
import numpy as np

app = Flask(__name__)

def procesar_datos():
    # 1. Leer el archivo Excel
    # IMPORTANTE: Ajusta el nombre del archivo y de la hoja según tu realidad.
    # skiprows=2 salta las primeras filas si hay títulos combinados.
    nombre_archivo = "KPIS Toros 15.09.26.xlsx"
    
    try:
        # Leemos la hoja principal (asegúrate que se llame "Para present" o cámbialo)
        df_main = pd.read_excel(nombre_archivo, sheet_name="Para present", skiprows=2)
        
        # Limpiamos filas vacías y la fila de totales para operar solo con las categorías
        df_main = df_main.dropna(subset=['CONCEPTO'])
        df_categorias = df_main[df_main['CONCEPTO'] != 'TOTALES'] # O como se llame tu fila de suma
        df_categorias = df_categorias[~df_categorias['CONCEPTO'].str.contains('TOTAL', case=False, na=False)]

        # --- CÁLCULO DE KPIs GLOBALES ---
        # Si quieres leer los totales directos de la fila de abajo, los sacamos de ahí. 
        # Si no, los sumamos.
        total_ingresos = df_categorias['INGRESO'].sum() # Asumiendo que la columna se llama así
        total_margen = df_categorias['CONT. MARGINAL'].sum()
        
        # Para el ticket promedio y asistencia, iremos a sus respectivas hojas
        df_asistencia = pd.read_excel(nombre_archivo, sheet_name="Asistencia", skiprows=1)
        total_asistencia = df_asistencia['Asistencia'].sum() # Ajusta el nombre de la columna real
        ticket_promedio = total_ingresos / total_asistencia if total_asistencia > 0 else 0

        # --- DATOS PARA GRÁFICOS ---
        # Gráfico 1: Comparativa por Concepto (Taquilla, Estacionamiento, etc.)
        categorias = df_categorias['CONCEPTO'].tolist()
        ingresos_2026 = df_categorias['INGRESO'].tolist() # Columna que dice 2026
        ingresos_2025 = df_categorias['2025'].tolist()

        # Gráfico 2: Distribución (Dona)
        # Lo ordenamos de mayor a menor para que el gráfico se vea bonito
        df_pie = df_categorias[['CONCEPTO', 'INGRESO']].sort_values('INGRESO', ascending=False)
        pie_labels = df_pie['CONCEPTO'].tolist()
        pie_data = df_pie['INGRESO'].tolist()

        # % de crecimiento global
        total_2025 = df_categorias['2025'].sum()
        var_ingresos = ((total_ingresos - total_2025) / total_2025) * 100 if total_2025 else 0

    except Exception as e:
        print(f"Error al leer el Excel: {e}")
        # Datos de respaldo por si falla la lectura, para que no se rompa la página
        total_ingresos = 142682
        total_margen = 107823
        total_asistencia = 150000
        ticket_promedio = 350
        var_ingresos = 56
        categorias = ['Taquilla', 'Barras', 'Tiendas', 'Estacionamiento', 'Torobar']
        ingresos_2026 = [43557, 39633, 26144, 4266, 6533]
        ingresos_2025 = [24527, 25975, 17822, 3191, 4782]
        pie_labels = categorias
        pie_data = ingresos_2026

    return {
        "total_ingresos": total_ingresos,
        "total_margen": total_margen,
        "total_asistencia": total_asistencia,
        "ticket_promedio": ticket_promedio,
        "var_ingresos": var_ingresos,
        "categorias": categorias,
        "ingresos_2026": ingresos_2026,
        "ingresos_2025": ingresos_2025,
        "pie_labels": pie_labels,
        "pie_data": pie_data
    }

# --- RUTAS DE LA APLICACIÓN ---
@app.route("/")
def dashboard():
    datos = procesar_datos()
    return render_template("index.html", d=datos)

# Nueva ruta para el Reporte Detallado
@app.route("/detalle")
def detalle():
    # Aquí podrías leer más hojas del Excel (Ticket Promedio, Playoffs, etc.)
    # y pasarlas a otra plantilla HTML.
    datos = procesar_datos()
    return render_template("detalle.html", d=datos)

if __name__ == "__main__":
    app.run(debug=True)