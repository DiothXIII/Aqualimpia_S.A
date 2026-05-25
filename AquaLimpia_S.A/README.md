## Análisis Técnico de AquaLimpia S.A

URL de [Repositorio Git - Diego Jara Carrasco](https://github.com/DiothXIII/Aqualimpia_S.A/tree/AquaLimpia_S.A)


## Objetivos del proyecto

* Analizar el desempeño de las plantas de tratamiento de aguas residuales para detectar posibles incumplimientos ambientales relacionados con la DBO.

* Apoyar la toma de decisiones basados en información recopilada y visualizaciones construidas con la misma.

---

## Librerías utilizadas
|Librerías utilizadas en Visual Studio Code con Python 3|
|---|
|pandas|
|matplotlib|
|plotly|
|Numpy|

---

## Proceso analítico

1. Carga del dataset en Python utilizando Pandas.
2. Exploración inicial de los datos y revisión de su estructura.
3. Limpieza y preparación de datos para análisis.
4. Análisis exploratorio mediante visualizaciones con Plotly.
5. Construcción de dashboards para interpretación operacional y ambiental.
6. Organización del proyecto en GitHub para asegurar reproducibilidad.

---

## Principales resultados

* Se identificaron diferencias en el desempeño de las plantas, observándose variaciones en los niveles de DBO de salida entre registros.
 

* La planta Norte y Centro presentan mayor frecuencia de incumplimientos normativos en comparación con la planta Sur.

* Se detectan variaciones en el consumo energético entre plantas, lo que sugiere diferencias en la eficiencia operacional.

* Las visualizaciones permiten identificar tendencias temporales en la calidad del efluente tratado.

---

## Estructura del repositorio

```
Aqualimpia_S.A
|
├─── dashboard
|    ├─ dashboard_ambiental.py
|    ├─ dashboard_exploratorio.py
|    ├─ dashboard_operaciones.py
|    └─ img           
|       ├─ dashboard_ambiental.png
|       ├─ dashboard_exploratorio.png
|       └─ dashboard_operaciones.png
|         
|
├─── dataset
|    └─ dataset_set_A_aguas_residuales.xlsx 
|
├─── notebooks
|    └─ Diego_Jara_Unidad3.pdf 
|     
├─── scripts
|    ├─ analisis_eficiencia.py
|    └─ eficiencia.py
|
├─── requirement.txt
└─── README.md

```

## Conclusión

*El análisis permitió identificar diferencias en el desempeño de las plantas de tratamiento, evidenciando variaciones en la eficiencia operacional, el consumo energético y el cumplimiento normativo. Estos resultados permiten apoyar la toma de decisiones en la mejora de procesos y la optimización del tratamiento de aguas residuales en AquaLimpia S. A.*
