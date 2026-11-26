"""Regenera las gráficas de la carpeta resultados/ a partir de los CSV de datos/.

Uso (desde la raíz del repositorio):
    pip install -r requirements.txt
    python scripts/generar_graficas.py
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

RAIZ = Path(__file__).resolve().parent.parent
DATOS = RAIZ / "datos"
SALIDA = RAIZ / "resultados"
SALIDA.mkdir(exist_ok=True)

NARANJA, AZUL = "#F5964A", "#4BA9C4"


def etiquetar(ax, barras):
    for b in barras:
        ax.annotate(f"{b.get_height():g}", (b.get_x() + b.get_width() / 2, b.get_height()),
                    ha="center", va="bottom", fontsize=8)


# 1) Tasa por rango de edad (nacional)
df = pd.read_csv(DATOS / "tasa_por_rango_edad_nacional.csv")
fig, ax = plt.subplots(figsize=(11, 5))
col = [NARANJA if i % 2 == 0 else AZUL for i in range(len(df))]
barras = ax.bar(df["rango_edad"], df["tasa_promedio_anual_2023_2025_x100mil"], color=col, width=1.0)
etiquetar(ax, barras)
ax.set_title("Tasa promedio anual de defunciones por suicidio (x100 mil hab.), 2023-2025")
ax.set_xlabel("Rango de edad"); ax.set_ylabel("Tasa x100 mil hab.")
plt.xticks(rotation=45, ha="right"); plt.tight_layout()
fig.savefig(SALIDA / "01_tasa_por_rango_edad_nacional.png", dpi=150); plt.close(fig)

# 2) Tendencia 25 a 29 años
df = pd.read_csv(DATOS / "tasa_25_29_por_anio.csv")
fig, ax = plt.subplots(figsize=(6, 4.5))
barras = ax.bar(df["anio"].astype(str), df["tasa_x100mil"], color=[NARANJA, AZUL, "#4A7EBB"])
etiquetar(ax, barras)
ax.set_title("Tasa de suicidios de 25 a 29 años en México")
ax.set_xlabel("Año"); ax.set_ylabel("Tasa x100 mil hab.")
plt.tight_layout(); fig.savefig(SALIDA / "02_tasa_25_29_por_anio.png", dpi=150); plt.close(fig)

# 3) Brecha por sexo
df = pd.read_csv(DATOS / "tasa_25_29_por_sexo.csv")
fig, ax = plt.subplots(figsize=(5.5, 5))
ax.pie(df["tasa_promedio_x100mil"], labels=[f"{s}, {t}" for s, t in zip(df["sexo"], df["tasa_promedio_x100mil"])],
       colors=[NARANJA, AZUL], autopct="%1.0f%%", startangle=90)
ax.set_title("Tasa por sexo, 25 a 29 años (2023-2025)")
plt.tight_layout(); fig.savefig(SALIDA / "03_tasa_25_29_por_sexo.png", dpi=150); plt.close(fig)

# 4) Chihuahua
df = pd.read_csv(DATOS / "tasa_chihuahua_por_rango_edad.csv")
fig, ax = plt.subplots(figsize=(11, 5))
col = [AZUL if i % 2 == 0 else NARANJA for i in range(len(df))]
barras = ax.bar(df["rango_edad"], df["tasa_promedio_anual_2023_2025_x100mil"], color=col, width=1.0)
etiquetar(ax, barras)
ax.set_title("Tasa promedio anual de defunciones (2023-2025) en Chihuahua")
ax.set_xlabel("Rango de edad"); ax.set_ylabel("Tasa x100 mil hab.")
plt.xticks(rotation=45, ha="right"); plt.tight_layout()
fig.savefig(SALIDA / "04_tasa_chihuahua_por_rango_edad.png", dpi=150); plt.close(fig)

# 5) Top 6 estados por defunciones promedio
df = pd.read_csv(DATOS / "defunciones_promedio_por_estado_top6.csv")
fig, ax = plt.subplots(figsize=(8, 4.5))
barras = ax.bar(df["entidad_federativa"], df["promedio_anual_defunciones_2023_2025"], color=AZUL)
etiquetar(ax, barras)
ax.set_title("Promedio anual de defunciones por entidad (2023-2025): 6 principales")
ax.set_ylabel("Defunciones")
plt.xticks(rotation=30, ha="right"); plt.tight_layout()
fig.savefig(SALIDA / "05_defunciones_top6_estados.png", dpi=150); plt.close(fig)

print("Gráficas generadas en", SALIDA)
