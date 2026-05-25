import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

#Cargar datos
df = pd.read_excel("dataset_set_A_aguas_residuales.xlsx")

#Crear subplots
fig = make_subplots(
    rows=2,
    cols=2,
    subplot_titles=(
        "DBO entrada vs salida",
        "Caudal de entrada por planta",
        "Consumo energético por planta",
        "Lodos generados por planta"
    )
)

#Gráfico 1: DBO entrada vs salida

dbo = df.groupby("fecha_registro")[
    ["DBO_entrada_mg_L", "DBO_salida_mg_L"]
].mean().reset_index()

fig.add_trace(
    go.Scatter(
        x=dbo["fecha_registro"],
        y=dbo["DBO_entrada_mg_L"],
        mode="lines",
        name="DBO Entrada"
    ),
    row=1,
    col=1
)

fig.add_trace(
    go.Scatter(
        x=dbo["fecha_registro"],
        y=dbo["DBO_salida_mg_L"],
        mode="lines",
        name="DBO Salida"
    ),
    row=1,
    col=1
)

#Gráfico 2: Caudal de entrada por planta

caudal = df.groupby("planta")[
    "caudal_entrada_m3_d"
].mean()

fig.add_trace(
    go.Bar(
        x=caudal.index,
        y=caudal.values,
        name="Caudal"
    ),
    row=1,
    col=2
)

#Gráfico 3: Consumo energético por planta

energia = df.groupby("planta")[
    "energia_aeracion_kWh"
].mean()

fig.add_trace(
    go.Bar(
        x=energia.index,
        y=energia.values,
        name="Energía"
    ),
    row=2,
    col=1
)

#Gráfico 4: Lodos generados por planta

lodos = df.groupby("planta")[
    "lodos_generados_kg_d"
].mean()

fig.add_trace(
    go.Bar(
        x=lodos.index,
        y=lodos.values,
        name="Lodos"
    ),
    row=2,
    col=2
)

#Actualizar diseño del dashboard

fig.update_layout(
    title="Dashboard Área de Operaciones - AquaLimpia S.A.",
    height=800,
    width=1200,
    showlegend=True
)
fig.show()