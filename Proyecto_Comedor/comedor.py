"""Análisis de datos del comedor UNH: lee los CSV, calcula tiempos y genera gráficos."""
import pandas as pd
import matplotlib.pyplot as plt
import os
os.makedirs("informe", exist_ok=True)

# 1. Leer los datos
maq = pd.read_csv("datos/maquina.csv")
mos = pd.read_csv("datos/mostrador.csv")
com = pd.read_csv("datos/comida.csv")
com = com[com["minutos_comiendo"] > 0]          # se descarta el dato 0 (error de anotación)

# 2. Tiempo entre una persona y la siguiente (segundos)
maq["entre_llegadas"] = maq["llegada_s"].diff()
mos["entre_llegadas"] = mos["llegada_s"].diff()

# 3. Resumen: mínimo, promedio y máximo de cada tiempo
def resumen(serie):
    return serie.min(), round(serie.mean(), 1), serie.max()

datos = {
    "Máquina - entre personas (s)": maq["entre_llegadas"].dropna(),
    "Máquina - escaneo (s)": maq["escaneo_s"],
    "Mostrador - entre personas (s)": mos["entre_llegadas"].dropna(),
    "Mostrador - servido (s)": mos["servido_s"],
    "Comida (min)": com["minutos_comiendo"],
}
lineas = []
for nombre, serie in datos.items():
    mn, prom, mx = resumen(serie)
    lineas.append(f"{nombre}: mín {mn} | prom {prom} | máx {mx} | n={len(serie)}")
print("\n".join(lineas))

# 4. Parámetros para AnyLogic
t_llegadas = maq["entre_llegadas"].mean()
print(f"\nSource -> exponential(1.0/{t_llegadas:.1f})  (segundos)")
print(f"Máquina -> triangular({maq['escaneo_s'].min()}, {round(maq['escaneo_s'].median())}, {maq['escaneo_s'].max()})")
print(f"Mostrador -> triangular({mos['servido_s'].min()}, {round(mos['servido_s'].median())}, {mos['servido_s'].max()})")

with open("informe/resumen.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(lineas))

# 5. Gráficos
for serie, titulo, archivo, xlabel in [
    (maq["entre_llegadas"].dropna(), "Tiempo entre personas en la máquina", "entre_personas_maquina.png", "Segundos"),
    (mos["servido_s"], "Tiempo de servido en el mostrador", "servido_mostrador.png", "Segundos"),
    (com["minutos_comiendo"], "Tiempo comiendo", "tiempo_comiendo.png", "Minutos"),
]:
    plt.figure(figsize=(6, 4))
    serie.plot(kind="hist", bins=8, edgecolor="black", title=titulo)
    plt.xlabel(xlabel); plt.ylabel("Personas")
    plt.tight_layout(); plt.savefig(f"informe/{archivo}"); plt.close()
print("\nGráficos guardados en informe/")