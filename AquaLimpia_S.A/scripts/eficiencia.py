import numpy as np
from joblib import dump

# Función para calcular la eficiencia de tratamiento de aguas residuales
def calcular_eficiencia(dbo_entrada, dbo_salida):

    eficiencia = (
        (dbo_entrada - dbo_salida)
        / dbo_entrada
    ) * 100

    return np.round(eficiencia, 2)

# Guardar respaldo del DataFrame con eficiencia calculada
def guardar_respaldo(dataframe, nombre_archivo):

    dump(dataframe, nombre_archivo)

    print("Respaldo guardado correctamente")