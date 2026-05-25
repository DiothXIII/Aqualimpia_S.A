import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

#Cargar datos
df = pd.read_excel(
    "dataset_set_A_aguas_residuales.xlsx"
)

#Crear subplots
fig = make_subplots(
    rows=2,
    cols=2,
    subplot_titles=(
        "DBO salida por planta",
        "Consumo energético por planta",
        "Tendencia temporal DBO salida",
        "Cumplimiento normativo"
    )
)

#Gráfico 1: DBO salida por planta

plantas = df.groupby("planta")[
    "DBO_salida_mg_L"
].mean()

fig.add_trace(
    go.Bar(
        x=plantas.index,
        y=plantas.values,
        name="DBO salida"
    ),
    row=1,
    col=1
)

#Gráfico 2: Consumo energético por planta

energia = df.groupby("planta")[
    "energia_aeracion_kWh"
].mean()

fig.add_trace(
    go.Bar(
        x=energia.index,
        y=energia.values,
        name="Energía"
    ),
    row=1,
    col=2
)

#Gráfico 3: Tendencia temporal DBO salida

dbo_tendencia = df.groupby(
    ["fecha_registro", "planta"]
)["DBO_salida_mg_L"].mean().reset_index()

for planta in dbo_tendencia["planta"].unique():
    datos_planta = dbo_tendencia[
        dbo_tendencia["planta"] == planta
    ]
    fig.add_trace(
        go.Scatter(
            x=datos_planta["fecha_registro"],
            y=datos_planta["DBO_salida_mg_L"],
            mode="lines",
            name=planta
        ),
        row=2,
        col=1
    )
    
#Gráfico 4: Cumplimiento normativo

df["estado_cumplimiento"] = df[
    "cumplimiento_norma"
].map({
    1: "Cumple",
    0: "No cumple"
})

cumplimiento_planta = df.groupby(
    ["planta", "estado_cumplimiento"]
).size().reset_index(name="cantidad")

for estado in cumplimiento_planta[
    "estado_cumplimiento"
].unique():

    datos = cumplimiento_planta[
        cumplimiento_planta[
            "estado_cumplimiento"
        ] == estado
    ]

    fig.add_trace(
        go.Bar(
            x=datos["planta"],
            y=datos["cantidad"],
            name=estado
        ),
        row=2,
        col=2
    )

# Actualiza el diseño del dashboard

fig.update_layout(
    title="Dashboard Exploratorio AquaLimpia S.A.",
    height=800,
    width=1200,
    showlegend=True
)
fig.show()