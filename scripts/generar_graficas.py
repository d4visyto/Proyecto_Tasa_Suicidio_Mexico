"""Calcula las tablas de resultados y genera las gráficas a partir de la base limpia.

Entrada:  datos/base_integrada_limpia.csv  (la genera notebooks/Limpieza_Base_de_Datos.ipynb)
Salidas:  tablas CSV en datos/ y gráficas PNG en resultados/

Uso (desde la raíz del repositorio):
    pip install -r requirements.txt
    python scripts/generar_graficas.py

Tasa por 100 mil hab. = promedio de defunciones 2023-2025 / población 2020 x 100,000
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
DATOS = RAIZ / "datos"
SALIDA = RAIZ / "resultados"
SALIDA.mkdir(exist_ok=True)

NARANJA, AZUL, GRIS = "#F5964A", "#4BA9C4", "#9AA5B1"
NO_ESTADOS = ["Total nacional", "Extranjero", "Entidad no especificada"]
NOMBRES_CORTOS = {"México": "Estado de México"}


# ----------------------------------------------------------------------------
# 0) Cargar la base limpia
# ----------------------------------------------------------------------------
base = pd.read_csv(DATOS / "base_integrada_limpia.csv")
base["Entidad federativa"] = base["Entidad federativa"].replace(NOMBRES_CORTOS)
ORDEN_EDAD = [g for g in base["Grupo de edad"].unique() if g not in ("Total", "No especificado")]


def filas_entidad(entidad):
    return base[base["Entidad federativa"] == entidad].set_index("Grupo de edad")


def tabla_por_edad(entidad):
    """Tasa por grupo de edad con frecuencia relativa, porcentaje y acumulada."""
    tasa = filas_entidad(entidad).loc[ORDEN_EDAD, "Tasa – Total"].round(2)
    t = pd.DataFrame({"rango_edad": ORDEN_EDAD,
                      "tasa_promedio_anual_2023_2025_x100mil": tasa.values})
    total = t["tasa_promedio_anual_2023_2025_x100mil"].sum()
    t["frecuencia_relativa"] = (t["tasa_promedio_anual_2023_2025_x100mil"] / total).round(9)
    t["porcentaje"] = (t["frecuencia_relativa"] * 100).round(2)
    t["frecuencia_acumulada"] = t["tasa_promedio_anual_2023_2025_x100mil"].cumsum().round(2)
    return t


nac = filas_entidad("Total nacional")

# ----------------------------------------------------------------------------
# 1) Pregunta general: rango de edad con la tasa más alta
# ----------------------------------------------------------------------------
t_edad = tabla_por_edad("Total nacional")
t_edad.to_csv(DATOS / "tasa_por_rango_edad_nacional.csv", index=False)
orden = t_edad.sort_values("tasa_promedio_anual_2023_2025_x100mil", ascending=False)
RANGO = orden["rango_edad"].iloc[0]
print(f"[1] Rango con la tasa más alta: {RANGO} ({orden.iloc[0, 1]}); "
      f"diferencia con el segundo: {orden.iloc[0, 1] - orden.iloc[1, 1]:.2f}")

# ----------------------------------------------------------------------------
# 2) Tendencia del rango identificado (2023-2025)
# ----------------------------------------------------------------------------
fila = nac.loc[RANGO]
anios = [2023, 2024, 2025]
tasas = [round(fila[f"Def. {a} – Total"] / fila["Pob. 2020 – Total"] * 1e5, 2) for a in anios]
t_anio = pd.DataFrame({"anio": anios, "tasa_x100mil": tasas})
t_anio["proporcion"] = (t_anio["tasa_x100mil"] / t_anio["tasa_x100mil"].sum()).round(2)
t_anio["porcentaje"] = (t_anio["proporcion"] * 100).round().astype(int)
t_anio["variacion_pct_vs_anio_anterior"] = (t_anio["tasa_x100mil"].pct_change() * 100).round(2)
t_anio.to_csv(DATOS / "tasa_25_29_por_anio.csv", index=False)
print(f"[2] Tasas {RANGO}: {tasas}; variación total {(tasas[-1] / tasas[0] - 1) * 100:.2f} %")

# ----------------------------------------------------------------------------
# 3) Brecha por sexo en el rango identificado
# ----------------------------------------------------------------------------
h, m = round(fila["Tasa – Hombres"], 2), round(fila["Tasa – Mujeres"], 2)
t_sexo = pd.DataFrame({"sexo": ["Hombres", "Mujeres"], "periodo": "2023-2025",
                       "grupo_edad": RANGO, "tasa_promedio_x100mil": [h, m]})
t_sexo["frecuencia_relativa"] = (t_sexo["tasa_promedio_x100mil"] / (h + m)).round(4)
t_sexo["porcentaje"] = (t_sexo["frecuencia_relativa"] * 100).round(2)
t_sexo.to_csv(DATOS / "tasa_25_29_por_sexo.csv", index=False)
print(f"[3] Hombres {h}, mujeres {m}; razón H/M = {h / m:.2f}")

# ----------------------------------------------------------------------------
# 4) Estados: casos, distribución de frecuencias y tasa por 100 mil hab.
# ----------------------------------------------------------------------------
est = base[(base["Grupo de edad"] == "Total") & (~base["Entidad federativa"].isin(NO_ESTADOS))]
est = est[["Entidad federativa", "Prom. 2023-25 – Total", "Tasa – Total"]].copy()
est.columns = ["entidad_federativa", "promedio_anual_defunciones_2023_2025", "tasa_x100mil"]
est = est.round(2)

top6 = est.sort_values("promedio_anual_defunciones_2023_2025", ascending=False).head(6)
top6 = top6[["entidad_federativa", "promedio_anual_defunciones_2023_2025"]].reset_index(drop=True)
top6.insert(0, "posicion", range(1, 7))
top6.to_csv(DATOS / "defunciones_promedio_por_estado_top6.csv", index=False)

bordes = np.arange(40, 1240 + 200, 200)
etiquetas = [f"{a:.1f} – {b - 0.1:.1f}" for a, b in zip(bordes[:-1], bordes[1:])]
fi = pd.cut(est["promedio_anual_defunciones_2023_2025"], bins=bordes, right=False,
            labels=etiquetas).value_counts(sort=False)
n = fi.sum()
dist = pd.DataFrame({"intervalo_clase": etiquetas, "fi": fi.values})
dist["pi"] = (dist["fi"] / n).round(2)
dist["porcentaje"] = (dist["fi"] / n * 100).round(1)
dist["fi_acumulada"] = dist["fi"].cumsum()
dist["pi_acumulada"] = (dist["fi_acumulada"] / n).round(2)
dist["porcentaje_acumulado"] = (dist["fi_acumulada"] / n * 100).round(1)
dist.to_csv(DATOS / "distribucion_frecuencias_estados.csv", index=False)

rank_tasa = est.sort_values("tasa_x100mil", ascending=False).reset_index(drop=True)
rank_tasa.insert(0, "posicion", range(1, len(rank_tasa) + 1))
rank_tasa.to_csv(DATOS / "ranking_estados_por_tasa.csv", index=False)
EST_TOP = rank_tasa["entidad_federativa"].iloc[0]
print(f"[4] Más casos: {top6.iloc[0, 1]} ({top6.iloc[0, 2]}); "
      f"mayor tasa: {EST_TOP} ({rank_tasa.iloc[0, 3]}), "
      f"después {rank_tasa.iloc[1, 1]} ({rank_tasa.iloc[1, 3]})")

t_chih = tabla_por_edad(EST_TOP)
t_chih.to_csv(DATOS / "tasa_chihuahua_por_rango_edad.csv", index=False)


# ----------------------------------------------------------------------------
# Gráficas
# ----------------------------------------------------------------------------
def etiquetar(ax, barras):
    for b in barras:
        ax.annotate(f"{b.get_height():g}", (b.get_x() + b.get_width() / 2, b.get_height()),
                    ha="center", va="bottom", fontsize=8)


def resaltar(valores, clave):
    return [NARANJA if v == clave else AZUL for v in valores]


# 1) Tasa por rango de edad (nacional)
fig, ax = plt.subplots(figsize=(11, 5))
barras = ax.bar(t_edad["rango_edad"], t_edad["tasa_promedio_anual_2023_2025_x100mil"],
                color=resaltar(t_edad["rango_edad"], RANGO), width=0.9)
etiquetar(ax, barras)
ax.set_title("Tasa promedio anual de defunciones por suicidio (x100 mil hab.), 2023-2025")
ax.set_xlabel("Rango de edad"); ax.set_ylabel("Tasa x100 mil hab.")
plt.xticks(rotation=45, ha="right"); plt.tight_layout()
fig.savefig(SALIDA / "01_tasa_por_rango_edad_nacional.png", dpi=150); plt.close(fig)

# 2) Tendencia 25 a 29 años
fig, ax = plt.subplots(figsize=(6.5, 4.5))
ax.plot(t_anio["anio"].astype(str), t_anio["tasa_x100mil"], marker="o", lw=2.5, color=NARANJA)
for x, y in zip(t_anio["anio"].astype(str), t_anio["tasa_x100mil"]):
    ax.annotate(f"{y:.2f}", (x, y), textcoords="offset points", xytext=(0, 8), ha="center")
ax.set_ylim(0, max(tasas) * 1.25)
ax.set_title(f"Tasa de suicidio de {RANGO} en México")
ax.set_xlabel("Año"); ax.set_ylabel("Tasa x100 mil hab.")
plt.tight_layout(); fig.savefig(SALIDA / "02_tasa_25_29_por_anio.png", dpi=150); plt.close(fig)

# 3) Brecha por sexo
fig, ax = plt.subplots(figsize=(5.5, 4.8))
barras = ax.bar(t_sexo["sexo"], t_sexo["tasa_promedio_x100mil"], color=[AZUL, NARANJA], width=0.6)
ax.bar_label(barras, labels=[f"{t} ({p:.0f} %)" for t, p in
                             zip(t_sexo["tasa_promedio_x100mil"], t_sexo["porcentaje"])])
ax.set_ylim(0, h * 1.2)
ax.set_title(f"Tasa por sexo, {RANGO} (2023-2025)")
ax.set_ylabel("Tasa x100 mil hab.")
plt.tight_layout(); fig.savefig(SALIDA / "03_tasa_25_29_por_sexo.png", dpi=150); plt.close(fig)

# 4) Estado con mayor tasa vs. patrón nacional
fig, ax = plt.subplots(figsize=(11, 5))
x = np.arange(len(ORDEN_EDAD))
barras = ax.bar(x, t_chih["tasa_promedio_anual_2023_2025_x100mil"], color=AZUL, width=0.8,
                label=EST_TOP)
etiquetar(ax, barras)
ax.plot(x, t_edad["tasa_promedio_anual_2023_2025_x100mil"], color="black", marker="o", lw=2,
        label="Nacional")
ax.set_xticks(x, ORDEN_EDAD, rotation=45, ha="right")
ax.set_title(f"Tasa promedio anual de defunciones (2023-2025) en {EST_TOP} vs. nacional")
ax.set_xlabel("Rango de edad"); ax.set_ylabel("Tasa x100 mil hab."); ax.legend(frameon=False)
plt.tight_layout(); fig.savefig(SALIDA / "04_tasa_chihuahua_por_rango_edad.png", dpi=150); plt.close(fig)

# 5) Top 6 estados por defunciones promedio
fig, ax = plt.subplots(figsize=(8, 4.5))
barras = ax.bar(top6["entidad_federativa"].replace({"Veracruz de Ignacio de la Llave": "Veracruz"}),
                top6["promedio_anual_defunciones_2023_2025"], color=AZUL)
etiquetar(ax, barras)
ax.set_title("Promedio anual de defunciones por entidad (2023-2025): 6 principales")
ax.set_ylabel("Defunciones")
plt.xticks(rotation=30, ha="right"); plt.tight_layout()
fig.savefig(SALIDA / "05_defunciones_top6_estados.png", dpi=150); plt.close(fig)

# 6) Ranking de estados por tasa
fig, ax = plt.subplots(figsize=(12, 5))
ax.bar(rank_tasa["entidad_federativa"], rank_tasa["tasa_x100mil"],
       color=resaltar(rank_tasa["entidad_federativa"], EST_TOP))
ax.axhline(round(nac.loc["Total", "Tasa – Total"], 2), color=GRIS, ls="--", label="Tasa nacional")
ax.set_title("Tasa promedio anual de suicidio por entidad (x100 mil hab.), 2023-2025")
ax.set_ylabel("Tasa x100 mil hab."); ax.legend(frameon=False)
plt.xticks(rotation=75, ha="right", fontsize=8); plt.tight_layout()
fig.savefig(SALIDA / "06_tasa_por_estado.png", dpi=150); plt.close(fig)

print("Tablas guardadas en", DATOS)
print("Gráficas guardadas en", SALIDA)
