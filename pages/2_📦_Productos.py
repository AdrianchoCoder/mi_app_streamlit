import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Productos", page_icon="📦")

st.title("📦 Catálogo de Productos")

st.image(
    "https://images.unsplash.com/photo-1523474253046-8cd2748b5fd2?w=800",
    caption="Nuestros Productos",
    use_column_width=True
)

# --- Datos ---
data = {
    "Nombre": ["Laptop Pro", "Mouse Inalámbrico", "Teclado Mecánico", "Monitor 4K", "Auriculares BT", "Webcam HD", "SSD 1TB"],
    "Categoría": ["Computadores", "Accesorios", "Accesorios", "Monitores", "Audio", "Accesorios", "Almacenamiento"],
    "Precio": [3500000, 85000, 220000, 1200000, 350000, 180000, 420000],
    "Stock": [12, 45, 30, 8, 25, 20, 15]
}
df = pd.DataFrame(data)

# --- Filtro por categoría ---
categorias = df["Categoría"].unique().tolist()
seleccion = st.multiselect(
    "Filtrar por categoría:",
    options=categorias,
    default=categorias
)

df_filtrado = df[df["Categoría"].isin(seleccion)]

st.dataframe(df_filtrado, use_container_width=True)

# --- Métrica ---
st.metric("Total de productos en catálogo", len(df_filtrado))

# --- Gráfico de barras ---
st.subheader("💰 Precio por Producto")

fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(df_filtrado["Nombre"], df_filtrado["Precio"], color="steelblue")
ax.set_xlabel("Producto")
ax.set_ylabel("Precio (COP)")
ax.set_title("Precio por Producto")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
st.pyplot(fig)