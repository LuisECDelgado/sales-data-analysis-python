
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ==========================================
# 1. CARGA Y LIMPIEZA DE DATOS
# ==========================================

df = pd.read_csv("data/ventas.csv")

df["fecha"] = pd.to_datetime(df["fecha"])

print("\n========== REVISION DE DATOS ==========")
print("Valores nulos:", df.isnull().sum().sum())
print("Registros duplicados:", df.duplicated().sum())
print("Total de registros:", len(df))

# ==========================================
# 2. CALCULO DE INDICADORES FINANCIEROS
# ==========================================

df["ingresos"] = df["cantidad"] * df["precio_unitario"]

df["costo_total"] = df["cantidad"] * df["costo_unitario"]

df["ganancia"] = df["ingresos"] - df["costo_total"]

df["margen_porcentaje"] = (
    df["ganancia"] / df["ingresos"]
) * 100

# ==========================================
# 3. RESUMEN GENERAL
# ==========================================

ingresos_totales = df["ingresos"].sum()
costos_totales = df["costo_total"].sum()
ganancia_total = df["ganancia"].sum()

margen_global = (
    ganancia_total / ingresos_totales
) * 100

print("\n========== RESUMEN GENERAL ==========")

print("Operaciones:", len(df))
print(f"Ingresos totales: {ingresos_totales:,.2f}")
print(f"Costos totales: {costos_totales:,.2f}")
print(f"Ganancia total: {ganancia_total:,.2f}")
print(f"Margen global: {margen_global:.2f}%")

# ==========================================
# 4. ANALISIS POR PRODUCTO
# ==========================================

print("\n========== VENTAS POR PRODUCTO ==========")

ventas_producto = df.groupby("producto").agg(
    unidades_vendidas=("cantidad", "sum"),
    ingresos=("ingresos", "sum"),
    ganancia=("ganancia", "sum")
)

ventas_producto = ventas_producto.sort_values(
    by="ingresos",
    ascending=False
)

print(ventas_producto.round(2))

# ==========================================
# 5. ANALISIS POR CATEGORIA
# ==========================================

print("\n========== VENTAS POR CATEGORIA ==========")

ventas_categoria = df.groupby("categoria").agg(
    unidades_vendidas=("cantidad", "sum"),
    ingresos=("ingresos", "sum"),
    ganancia=("ganancia", "sum")
)

ventas_categoria = ventas_categoria.sort_values(
    by="ingresos",
    ascending=False
)

print(ventas_categoria.round(2))

# ==========================================
# 6. ANALISIS POR CIUDAD
# ==========================================

print("\n========== VENTAS POR CIUDAD ==========")

ventas_ciudad = df.groupby("ciudad").agg(
    operaciones=("ingresos", "count"),
    ingresos=("ingresos", "sum"),
    ganancia=("ganancia", "sum")
)

ventas_ciudad = ventas_ciudad.sort_values(
    by="ingresos",
    ascending=False
)

print(ventas_ciudad.round(2))

# ==========================================
# 7. ANALISIS POR VENDEDOR
# ==========================================

print("\n========== RESULTADOS POR VENDEDOR ==========")

ventas_vendedor = df.groupby("vendedor").agg(
    operaciones=("ingresos", "count"),
    ingresos=("ingresos", "sum"),
    ganancia=("ganancia", "sum")
)

ventas_vendedor = ventas_vendedor.sort_values(
    by="ingresos",
    ascending=False
)

print(ventas_vendedor.round(2))

# ==========================================
# 8. ANALISIS MENSUAL
# ==========================================

print("\n========== EVOLUCION MENSUAL ==========")

df["mes"] = df["fecha"].dt.to_period("M").astype(str)

ventas_mensuales = df.groupby("mes").agg(
    operaciones=("ingresos", "count"),
    ingresos=("ingresos", "sum"),
    ganancia=("ganancia", "sum")
)

print(ventas_mensuales.round(2))




# ==========================================
# 9. VISUALIZACION DE DATOS
# ==========================================

# Crear carpeta para guardar los graficos
os.makedirs("reports/graficos", exist_ok=True)

# Configuracion visual
sns.set_theme(style="whitegrid")

# ------------------------------------------
# GRAFICO 1: INGRESOS POR PRODUCTO
# ------------------------------------------

plt.figure(figsize=(10, 6))

sns.barplot(
    data=ventas_producto.reset_index(),
    x="ingresos",
    y="producto",
    hue="producto",
    palette="viridis",
    legend=False
)

plt.title("Ingresos por producto")
plt.xlabel("Ingresos")
plt.ylabel("Producto")
plt.tight_layout()

plt.savefig("reports/graficos/ingresos_producto.png")
plt.close()

# ------------------------------------------
# GRAFICO 2: GANANCIAS POR CATEGORIA
# ------------------------------------------

plt.figure(figsize=(9, 5))

sns.barplot(
    data=ventas_categoria.reset_index(),
    x="categoria",
    y="ganancia",
    hue="categoria",
    palette="magma",
    legend=False
)

plt.title("Ganancias por categoria")
plt.xlabel("Categoria")
plt.ylabel("Ganancia")
plt.tight_layout()

plt.savefig("reports/graficos/ganancias_categoria.png")
plt.close()

# ------------------------------------------
# GRAFICO 3: INGRESOS POR CIUDAD
# ------------------------------------------

plt.figure(figsize=(9, 5))

sns.barplot(
    data=ventas_ciudad.reset_index(),
    x="ciudad",
    y="ingresos",
    hue="ciudad",
    palette="crest",
    legend=False
)

plt.title("Ingresos por ciudad")
plt.xlabel("Ciudad")
plt.ylabel("Ingresos")
plt.tight_layout()

plt.savefig("reports/graficos/ingresos_ciudad.png")
plt.close()

# ------------------------------------------
# GRAFICO 4: INGRESOS POR VENDEDOR
# ------------------------------------------

plt.figure(figsize=(8, 5))

sns.barplot(
    data=ventas_vendedor.reset_index(),
    x="vendedor",
    y="ingresos",
    hue="vendedor",
    palette="Set2",
    legend=False
)

plt.title("Ingresos por vendedor")
plt.xlabel("Vendedor")
plt.ylabel("Ingresos")
plt.tight_layout()

plt.savefig("reports/graficos/ingresos_vendedor.png")
plt.close()

# ------------------------------------------
# GRAFICO 5: EVOLUCION MENSUAL
# ------------------------------------------

plt.figure(figsize=(10, 5))

sns.lineplot(
    data=ventas_mensuales.reset_index(),
    x="mes",
    y="ingresos",
    marker="o",
    linewidth=2.5
)

plt.title("Evolucion mensual de ingresos")
plt.xlabel("Mes")
plt.ylabel("Ingresos")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("reports/graficos/evolucion_mensual.png")
plt.close()

print("\n========== GRAFICOS GENERADOS ==========")
print("Se generaron 5 graficos individuales y 1 dashboard.")

# ==========================================
# 10. DASHBOARD GENERAL DE VENTAS
# ==========================================

# Crear la estructura del dashboard
fig = plt.figure(figsize=(16, 11))

fig.suptitle(
    "DASHBOARD GENERAL DE VENTAS",
    fontsize=20,
    fontweight="bold"
)

gs = fig.add_gridspec(
    3, 4,
    height_ratios=[0.8, 2, 2]
)

# ------------------------------------------
# INDICADORES PRINCIPALES
# ------------------------------------------

indicadores = [
    ("INGRESOS TOTALES", f"{ingresos_totales:,.2f}"),
    ("GANANCIA TOTAL", f"{ganancia_total:,.2f}"),
    ("MARGEN GLOBAL", f"{margen_global:.2f}%"),
    ("OPERACIONES", str(len(df)))
]

for i, (titulo, valor) in enumerate(indicadores):

    ax = fig.add_subplot(gs[0, i])

    ax.text(
        0.5, 0.65, titulo,
        ha="center",
        fontsize=11,
        fontweight="bold"
    )

    ax.text(
        0.5, 0.25, valor,
        ha="center",
        fontsize=17,
        color="darkgreen"
    )

    ax.axis("off")

# ------------------------------------------
# GRAFICO 1: EVOLUCION MENSUAL
# ------------------------------------------

ax1 = fig.add_subplot(gs[1, 0:2])

sns.lineplot(
    data=ventas_mensuales.reset_index(),
    x="mes",
    y="ingresos",
    marker="o",
    linewidth=2.5,
    ax=ax1
)

ax1.set_title("Evolucion mensual de ingresos")
ax1.set_xlabel("Mes")
ax1.set_ylabel("Ingresos")
ax1.tick_params(axis="x", rotation=30)

# ------------------------------------------
# GRAFICO 2: INGRESOS POR PRODUCTO
# ------------------------------------------

ax2 = fig.add_subplot(gs[1, 2:4])

sns.barplot(
    data=ventas_producto.reset_index(),
    x="ingresos",
    y="producto",
    hue="producto",
    palette="viridis",
    legend=False,
    ax=ax2
)

ax2.set_title("Ingresos por producto")
ax2.set_xlabel("Ingresos")
ax2.set_ylabel("Producto")

# ------------------------------------------
# GRAFICO 3: GANANCIAS POR CATEGORIA
# ------------------------------------------

ax3 = fig.add_subplot(gs[2, 0:2])

sns.barplot(
    data=ventas_categoria.reset_index(),
    x="categoria",
    y="ganancia",
    hue="categoria",
    palette="magma",
    legend=False,
    ax=ax3
)

ax3.set_title("Ganancias por categoria")
ax3.set_xlabel("Categoria")
ax3.set_ylabel("Ganancia")

# ------------------------------------------
# GRAFICO 4: INGRESOS POR CIUDAD
# ------------------------------------------

ax4 = fig.add_subplot(gs[2, 2:4])

sns.barplot(
    data=ventas_ciudad.reset_index(),
    x="ciudad",
    y="ingresos",
    hue="ciudad",
    palette="crest",
    legend=False,
    ax=ax4
)

ax4.set_title("Ingresos por ciudad")
ax4.set_xlabel("Ciudad")
ax4.set_ylabel("Ingresos")

# Ajustar espacios
plt.tight_layout(rect=[0, 0, 1, 0.94])

# Guardar dashboard
plt.savefig(
    "reports/graficos/dashboard_ventas.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

print("\nDashboard generado correctamente.")

print("\n========== ANALISIS FINALIZADO ==========")