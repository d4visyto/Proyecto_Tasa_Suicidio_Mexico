# Sobre los datos

| Archivo | Contenido |
|---|---|
| `Mental_Poblacion_integrado.xlsx` | Base original integrada. Hoja *Base integrada*: una fila por entidad y grupo de edad. La hoja *Notas* explica cómo se integró. |
| `base_integrada_limpia.csv` | Base después de la limpieza (la genera `notebooks/Limpieza_Base_de_Datos.ipynb`). |
| `tasa_por_rango_edad_nacional.csv` | Tasa por grupo de edad a nivel nacional. |
| `tasa_25_29_por_anio.csv` | Tasa de 25 a 29 años en 2023, 2024 y 2025, con su variación porcentual. |
| `tasa_25_29_por_sexo.csv` | Tasa de 25 a 29 años para hombres y mujeres. |
| `defunciones_promedio_por_estado_top6.csv` | Las 6 entidades con más defunciones promedio al año. |
| `distribucion_frecuencias_estados.csv` | Distribución de frecuencias de las 32 entidades según su promedio anual de defunciones. |
| `ranking_estados_por_tasa.csv` | Las 32 entidades ordenadas por tasa por 100 mil habitantes. |
| `tasa_chihuahua_por_rango_edad.csv` | Tasa por grupo de edad en Chihuahua, el estado con la tasa más alta. |

Las tablas de resultados las calcula `scripts/generar_graficas.py` a partir de `base_integrada_limpia.csv`.

**Tasa por 100 mil habitantes** = promedio de defunciones 2023-2025 ÷ población 2020 × 100,000.

**Fuentes:**

- INEGI. *Tabulados interactivos: Salud mental* (Mental_06): defunciones por suicidio, CIE-10 X60-X84, Estadísticas de Defunciones Registradas 2023-2025.
- INEGI. *Tabulados interactivos: Población* (Población_01): Censo de Población y Vivienda 2020.

**Limitación:** el denominador es la población del Censo 2020, no la de 2023-2025, así que las tasas son aproximadas.

Los enlaces completos están en la sección *Referencias* del README.
