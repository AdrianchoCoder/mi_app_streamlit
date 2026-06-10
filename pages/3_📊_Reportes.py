import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import io
from datetime import date

st.set_page_config(page_title="Reportes", page_icon="📊")

st.title("📊 Dashboards y Reportes")

# --- KPIs ---
col1, col2, col3 = st.columns(3)
col1.metric("💵 Ventas Totales", "$128.450.000", "+12%")
col2.metric("👥 Clientes Activos", "342", "+5")
col3.metric("📦 Productos Vendidos", "1.284", "+89")

st.divider()

# --- Selector de fechas ---
st.subheader("📅 Rango de Fechas")
rango = st.date_input(
    "Selecciona el rango del reporte:",
    value=(date(2024, 1, 1), date(2024, 12, 31))
)

# --- Datos de ventas mensuales ---
meses = ["Ene", "Feb", "Mar", "Abr", "May", "Jun",
         "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"]
ventas = [8200000, 9500000, 7800000, 11000000, 12500000, 10300000,
          9800000, 13200000, 11500000, 14000000, 12800000, 8550000]

df_ventas = pd.DataFrame({"Mes": meses, "Ventas": ventas})

# --- Gráfico de líneas ---
st.subheader("📈 Ventas por Mes")

fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(df_ventas["Mes"], df_ventas["Ventas"], marker="o", color="steelblue", linewidth=2.5)
ax.fill_between(df_ventas["Mes"], df_ventas["Ventas"], alpha=0.15, color="steelblue")
ax.set_xlabel("Mes")
ax.set_ylabel("Ventas (COP)")
ax.set_title("Ventas Mensuales 2024")
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"${x/1e6:.1f}M"))
plt.xticks(rotation=45)
plt.tight_layout()
st.pyplot(fig)

# --- Botón de descarga ---
st.subheader("⬇️ Descargar Reporte")

csv_buffer = io.StringIO()
df_ventas.to_csv(csv_buffer, index=False)
csv_data = csv_buffer.getvalue()

st.download_button(
    label="📥 Descargar Reporte CSV",
    data=csv_data,
    file_name="reporte_ventas_2024.csv",
    mime="text/csv"
)