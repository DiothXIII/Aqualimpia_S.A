import pandas as pd

from eficiencia import (
    calcular_eficiencia,
    guardar_respaldo
)

# Cargar dataset

df = pd.read_excel(
    "dataset_set_A_aguas_residuales.xlsx"
)

# Calcular eficiencia

df["eficiencia_tratamiento"] = calcular_eficiencia(
    df["DBO_entrada_mg_L"],
    df["DBO_salida_mg_L"]
)

# Guardar respaldo

guardar_respaldo(
    df,
    "respaldo_dataset.joblib"
)

# Mostrar resultados

print(df.head())