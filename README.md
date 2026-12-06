# Análisis sobre la tasa de suicidio en México

Proyecto final de la materia **Introducción a la Ciencia de Datos** (Universidad Veracruzana), impartida por **Cecilia Cruz López**.

Análisis estadístico descriptivo de las defunciones por suicidio en México (2023-2025) a partir de datos oficiales del INEGI, para identificar en qué rango de edad se concentra la tasa más alta, cómo ha cambiado, cómo difiere entre hombres y mujeres y qué estados destacan.

> **Nota:** este es un trabajo académico de carácter estadístico. Si tú o alguien cercano está pasando por un momento difícil, busca apoyo profesional o llama a la **Línea de la Vida: 800 911 2000** (México).

---

## Descripción del problema

El suicidio es un fenómeno complejo de salud pública que requiere considerar factores individuales, sociales, culturales y económicos. Según la OMS (2025), cada año fallecen alrededor de 720 mil personas por suicidio en el mundo, y es una de las principales causas de muerte entre las personas de 15 a 29 años. En México, el INEGI (2025) registró 8,709 defunciones por suicidio, equivalentes a una tasa de 6.7 por cada 100 mil habitantes.

### Pregunta general

¿Cuál es el rango de edad con el mayor índice de suicidio en México?

### Preguntas específicas

1. ¿Cómo ha cambiado la tasa de suicidio en ese rango de edad a lo largo de los años?
2. ¿Existen diferencias en la tasa de suicidio en ese rango de edad entre hombres y mujeres?
3. ¿Cuáles son los estados con mayor número de casos y se repiten en ellos los mismos patrones de edad?

## Objetivos

**Objetivo principal:** determinar el rango de edad con el mayor índice de suicidio en México mediante el procesamiento de registros estadísticos oficiales.

**Objetivos específicos:**

1. Examinar la tendencia de la tasa de suicidio en dicho rango de edad a lo largo de los años.
2. Comparar la tasa por rango de edad entre hombres y mujeres para detectar disparidades por sexo.
3. Identificar las entidades federativas con mayor incidencia de casos y analizar si comparten los mismos patrones de distribución por edad.

## Datos

| Aspecto | Detalle |
|---|---|
| Fuente | INEGI: registros de defunciones por suicidio (*Tabulados interactivos* de Salud mental) y población (*Tabulados interactivos* de Población) |
| Periodo | 2023-2025 |
| Cobertura | 32 entidades federativas, por grupo quinquenal de edad y sexo |
| Base de trabajo | [`datos/Mental_Poblacion_integrado.xlsx`](datos/Mental_Poblacion_integrado.xlsx), hoja *Base integrada*: 665 filas × 24 columnas (población 2020, defunciones 2023, 2024 y 2025 por sexo, promedio 2023-25 y tasas por 100 mil habitantes) |

La carpeta [`datos/`](datos/) contiene la base original, la base limpia y las tablas de resultados en CSV, que se calculan a partir de la base. Detalles en [`datos/LEEME_datos.md`](datos/LEEME_datos.md).

## Metodología

Se hizo una búsqueda y revisión de información estadística en fuentes oficiales y se seleccionó la base de datos del INEGI, porque contiene registros estadísticos oficiales sobre defunciones por causa de muerte. La información comprende el periodo 2023-2025 y las 32 entidades federativas; se consultó el sitio del INEGI, se identificó el conjunto de registros de defunciones por suicidio y se descargó para usarlo como fuente principal.

La base original está integrada por siete variables: entidad federativa, causa de defunción, año, total de suicidios, casos de hombres, casos de mujeres y casos de sexo no especificado. Se usó Python para trabajar con la base, organizar los registros y procesarlos (revisión de datos, clasificación por año y entidad federativa). Después se realiza un análisis estadístico descriptivo con gráficas que permiten comparar la frecuencia de los casos entre entidades, años y sexo.

### Limpieza y preparación de datos

El notebook [`notebooks/Limpieza_Base_de_Datos.ipynb`](notebooks/Limpieza_Base_de_Datos.ipynb) realiza:

1. **Carga y formato:** lectura de la hoja *Base integrada*, limpieza de espacios en texto y conversión de columnas a numéricas. Resultado: 665 filas × 24 columnas, sin filas duplicadas.
2. **Diagnóstico de faltantes:** los valores nulos están en población 2020 (38 filas, 5.71 %) y en las tasas (71 filas, 10.68 %). Corresponden a categorías sin población censal (*Extranjero* y *Entidad no especificada*) y a la edad *No especificado*, por lo que se conservaron como nulos y no se imputaron (`IMPUTAR_NUMERICAS = False`).
3. **Valores atípicos:** revisión con la regla del rango intercuartílico (1.5 × RIC) y diagramas de caja. No hay valores negativos.
4. **Salida:** tabla limpia [`datos/base_integrada_limpia.csv`](datos/base_integrada_limpia.csv).

### Análisis

El script [`scripts/generar_graficas.py`](scripts/generar_graficas.py) calcula todas las tablas de resultados a partir de la base limpia, las guarda en `datos/` y genera las gráficas en `resultados/`. El notebook [`notebooks/Analisis_Resultados.ipynb`](notebooks/Analisis_Resultados.ipynb) ejecuta el script y muestra las tablas y las gráficas de cada pregunta.

### Operacionalización de las variables

| Variable | Descripción | Tipo | Escala de medición |
|---|---|---|---|
| Entidad federativa | Entidad de México donde se registró el hecho | Cualitativa | Nominal |
| Causa de defunción | Método o mecanismo específico registrado como causa de la defunción | Cualitativa | Nominal |
| Año de registro | Periodo anual en el que fue registrada y contabilizada la defunción | Cuantitativa | De razón |
| Sexo | Clasificación biológica de la persona fallecida registrada en el informe | Cualitativa | Nominal |
| Número de defunciones | Frecuencia absoluta de defunciones registradas para cada combinación de entidad, causa, año y sexo | Cuantitativa | De razón |

### Diseño estadístico

Todos los análisis usan la **tasa de suicidio por cada 100 mil habitantes**, calculada como defunciones entre población, multiplicado por 100,000, para poder comparar grupos y entidades de distinto tamaño.

| Objetivo | Técnica estadística | Propósito |
|---|---|---|
| Principal | Tasa promedio por grupo de edad, tabla e histograma | Identificar el rango de edad con la tasa más alta |
| Específico 1 | Gráfica de líneas y variación porcentual | Describir la tendencia del rango identificado entre 2023 y 2025 |
| Específico 2 | Tasas promedio por sexo, gráfica de barras y razón hombres/mujeres | Detectar la brecha por sexo |
| Específico 3 | Promedio anual de defunciones, ranking, tabla de distribución de frecuencias y tasa por 100 mil habitantes | Identificar los estados con mayor incidencia y comparar su patrón de edad con el nacional |

## Herramientas

Python (`pandas`, `numpy`, `matplotlib`, `scikit-learn`) para la limpieza, el cálculo de tablas y las gráficas; Excel para la exploración inicial; Jupyter Notebook para documentar el proceso.

Se usó IA (Claude) como apoyo para organizar el repositorio y escribir el script que calcula las tablas y gráficas desde la base. El planteamiento, la limpieza de datos, el análisis en Excel y las conclusiones son del equipo; los resultados del script coinciden con las tablas calculadas por el equipo.

## Resultados preliminares

### 1. Rango de edad con la tasa más alta

El grupo de **25 a 29 años** tiene la tasa más alta: **12.94** por cada 100 mil habitantes, seguido de 30 a 34 años (12.70) y 20 a 24 años (11.64). La diferencia entre los dos primeros es de apenas 0.24, por lo que el riesgo se concentra en el tramo de **20 a 34 años**, con el pico en 25 a 29. La tasa sube con fuerza desde los 15 años, llega al máximo en la adultez joven y desciende gradualmente.

![Tasa por rango de edad](resultados/01_tasa_por_rango_edad_nacional.png)

### 2. Cambio a lo largo de los años (25 a 29 años)

| Año | Tasa x100 mil |
|---|---|
| 2023 | 13.53 |
| 2024 | 12.87 |
| 2025 | 12.41 |

La tasa bajó cada año, aproximadamente **8 %** en tres años, aunque este sigue siendo el grupo con la tasa más alta.

![Tendencia 25 a 29](resultados/02_tasa_25_29_por_anio.png)

### 3. Diferencias entre hombres y mujeres (25 a 29 años)

| Sexo | Tasa promedio x100 mil | Proporción |
|---|---|---|
| Hombres | 21.37 | 81.19 % |
| Mujeres | 4.95 | 18.81 % |

La brecha es notoria: la tasa en hombres es cerca de **4.3 veces** la de mujeres. Es la diferencia más fuerte del análisis hasta el momento.

![Brecha por sexo](resultados/03_tasa_25_29_por_sexo.png)

### 4. Estados con más casos y patrones de edad

Por **promedio anual de defunciones** destacan el Estado de México (1,238.67), Jalisco (708), Chihuahua (537), Guanajuato (516) y la Ciudad de México (440.33). Veracruz ocupa el sexto lugar con 388.67. Los casos están muy concentrados: 19 de las 32 entidades (59.4 %) están en el intervalo más bajo (40 a 239.9 defunciones).

![Top 6 estados](resultados/05_defunciones_top6_estados.png)

Al usar la **tasa por 100 mil habitantes**, que ajusta por el tamaño de la población, el estado con la tasa más alta es **Chihuahua** (14.35), seguido muy de cerca por Yucatán (14.15) y después por Aguascalientes (11.67) y Quintana Roo (11.59). La tasa nacional es 7.18.

![Tasa por estado](resultados/06_tasa_por_estado.png)

En Chihuahua, el pico está entre 25 y 34 años (23.47 y 23.82), como a nivel nacional, pero con una diferencia importante: la tasa **vuelve a subir en personas mayores de 80 años** (15.93 y 19.39), algo que no se observa a nivel nacional.

![Chihuahua por rango de edad](resultados/04_tasa_chihuahua_por_rango_edad.png)

## Conclusión preliminar

El suicidio en México se concentra en adultos jóvenes de 25 a 29 años, con un grupo cercano de 30 a 34. En ese rango la tasa disminuyó ligeramente entre 2023 y 2025 y afecta sobre todo a hombres (alrededor de 8 de cada 10 casos). Chihuahua, el estado con la tasa más alta por 100 mil habitantes, repite el patrón de edad, con un segundo pico en la vejez.

## Cronograma de actividades

El cronograma completo está en [`docs/Cronograma_de_actividades.pdf`](docs/Cronograma_de_actividades.pdf).

![Cronograma de actividades, página 1](docs/cronograma_pagina_1.png)

![Cronograma de actividades, página 2](docs/cronograma_pagina_2.png)

| Fecha (2026) | Actividad |
|---|---|
| 1 oct | Elección del tema de investigación |
| 6 oct | Formulación de las preguntas de investigación |
| 7 oct | Recopilación de información en OMS, INEGI y Our World in Data |
| 21 oct | Redacción de la descripción del problema y elaboración de la presentación |
| 22 oct | Presentación de la descripción del problema |
| 27-29 oct | Definición de objetivos (principal y específicos) |
| 10 nov | Metodología del proyecto |
| 11 nov | Operacionalización de las variables |
| 12 nov | Diseño estadístico y cronograma de actividades |
| 18-24 nov | Resultados preliminares |
| 25-26 nov | Inicio y avance del repositorio de GitHub |
| 1 dic | Integración de la base de datos al repositorio y corrección de los resultados preliminares |
| 2 dic | Notebook de análisis, tablas y gráficas generadas a partir de la base de datos |
| 3 dic | Actualización del README y del cronograma; conclusión del repositorio |

## Estructura del repositorio

```
Proyecto_Tasa_Suicidio_Mexico/
├── datos/
│   ├── LEEME_datos.md
│   ├── Mental_Poblacion_integrado.xlsx      # base original integrada (INEGI)
│   ├── base_integrada_limpia.csv            # base después de la limpieza
│   ├── tasa_por_rango_edad_nacional.csv
│   ├── tasa_25_29_por_anio.csv
│   ├── tasa_25_29_por_sexo.csv
│   ├── tasa_chihuahua_por_rango_edad.csv
│   ├── defunciones_promedio_por_estado_top6.csv
│   ├── distribucion_frecuencias_estados.csv
│   └── ranking_estados_por_tasa.csv
├── notebooks/
│   ├── Limpieza_Base_de_Datos.ipynb
│   └── Analisis_Resultados.ipynb
├── docs/
│   ├── Descripcion_del_problema.pdf
│   ├── Resultados_preliminares.pdf
│   ├── Cronograma_de_actividades.pdf
│   ├── cronograma_pagina_1.png
│   └── cronograma_pagina_2.png
├── resultados/        # gráficas (.png)
├── scripts/
│   └── generar_graficas.py
├── README.md
└── requirements.txt
```

## Cómo reproducir

```bash
pip install -r requirements.txt
cd notebooks
jupyter notebook
```

1. Ejecuta `Limpieza_Base_de_Datos.ipynb`: lee `datos/Mental_Poblacion_integrado.xlsx` y genera `datos/base_integrada_limpia.csv`.
2. Ejecuta `Analisis_Resultados.ipynb`: calcula las tablas y las gráficas y las muestra.

Los notebooks usan rutas relativas (`../datos/`), así que deben abrirse desde la carpeta `notebooks/`. También puedes generar solo las tablas y las gráficas desde la raíz del repositorio con `python scripts/generar_graficas.py`.

En Google Colab, sube el archivo de Excel y cambia la variable `archivo` en la primera celda de código.

## Autores

- Esmeralda Belen Colohua Colohua
- Ana Fernanda Rodriguez Espinosa
- Valeria Yuleni Renteria Nava
- Alana Isabel Quevedo López
- David Diaz Delgado

## Referencias

- Hernández-Bringas, H. H., & Flores-Arenales, R. (2011). El suicidio en México. *Papeles de Población, 17*(68), 69-101.
- INEGI. (2025). [Estadísticas a propósito del Día Mundial para la Prevención del Suicidio](https://www.inegi.org.mx/contenidos/saladeprensa/aproposito/2025/EAP_Suicidio_25.pdf).
- INEGI. (s. f.). [Tabulados interactivos: Población](https://www.inegi.org.mx/app/tabulados/interactivos/?pxq=Poblacion_Poblacion_01_e60cd8cf-927f-4b94-823e-972457a12d4b&idrt=123&opc=t).
- INEGI. (s. f.). [Tabulados interactivos: Salud mental](https://www.inegi.org.mx/app/tabulados/interactivos/?pxq=Salud_Mental_06_cfcbc2db-ee2d-4241-a347-6e1aad90ef14).
- DGIS & INCOBSS. (2024). [Georreferenciación de Suicidios en Veracruz 2024](https://incobss.ssaver.gob.mx/Ceca/MapaSuicidios).
- Cruz, C., & UV. (2005). [UniVerso: Preocupante, la tendencia al alza del suicidio en el estado de Veracruz, No. 203](https://www.uv.mx/universohemeroteca/203/investigacion/invest10.htm).
- National Institute of Mental Health. (2025, agosto). [Suicide](https://www.nimh.nih.gov/health/statistics/suicide).
- OMS. (2025). [Suicidio](https://www.who.int/es/news-room/fact-sheets/detail/suicide).
- UNICEF. (2017). [Comunicación, infancia y adolescencia. Guía para periodistas: Suicidio](https://www.unicef.org/argentina/media/1536/file/suicidio.pdf).
