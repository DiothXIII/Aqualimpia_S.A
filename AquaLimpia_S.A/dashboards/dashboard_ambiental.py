import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

#Cargar datos
df = pd.read_excel("dataset_set_A_aguas_residuales.xlsx")


# Convertir cumplimiento

df["estado_cumplimiento"] = df[
    "cumplimiento_norma"
].map({
    1: "Cumple",
    0: "No cumple"
})

#Crear subplots
fig = make_subplots(
    rows=3,
    cols=1,
    subplot_titles=(
        "Tendencia temporal DBO salida",
        "DBO salida promedio por planta",
        "Cumplimiento normativo"
    )
)

# Gráfico 1: Tendencia temporal DBO salida

dbo_tendencia = df.groupby(
    ["fecha_registro", "planta"]
)["DBO_salida_mg_L"].mean().reset_index()

for planta in dbo_tendencia["planta"].unique():
    datos = dbo_tendencia[
        dbo_tendencia["planta"] == planta
    ]

    fig.add_trace(
        go.Scatter(
            x=datos["fecha_registro"],
            y=datos["DBO_salida_mg_L"],
            mode="lines",
            name=planta
        ),
        row=1,
        col=1
    )
    
# Gráfico 2: DBO salida promedio por planta

dbo_planta = df.groupby("planta")[
    "DBO_salida_mg_L"
].mean()

fig.add_trace(
    go.Bar(
        x=dbo_planta.index,
        y=dbo_planta.values,
        name="DBO salida"
    ),
    row=2,
    col=1
)

# Gráfico 3: Cumplimiento normativo

cumplimiento = df.groupby(
    ["planta", "estado_cumplimiento"]
).size().reset_index(name="cantidad")

for estado in cumplimiento[
    "estado_cumplimiento"
].unique():

    datos = cumplimiento[
        cumplimiento[
            "estado_cumplimiento"
        ] == estado
    ]

    fig.add_trace(
        go.Bar(
            x=datos["planta"],
            y=datos["cantidad"],
            name=estado
        ),
        row=3,
        col=1
    )
    
# Actualizar diseño

fig.update_layout(
    title="Dashboard Gestión Ambiental - AquaLimpia S.A.",
    height=800,
    width=1200,
    showlegend=True
)
fig.show()