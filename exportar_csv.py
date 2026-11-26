# ============================================================
# Crea el fichero temperaturas.csv para la unidad de NumPy.
# Pide a Open-Meteo las mismas temperaturas del Reto 1
# (Jaén, enero 2025) y las guarda en un CSV separado por comas.
# ============================================================

import requests

url = "https://archive-api.open-meteo.com/v1/archive"
parametros = {
    "latitude": 37.7796,
    "longitude": -3.7849,
    "start_date": "2025-01-01",
    "end_date": "2025-01-31",
    "daily": "temperature_2m_mean,temperature_2m_max,temperature_2m_min",
    "timezone": "Europe/Madrid",
}
# Igual que en meteorologia.py: pido los datos y los convierto en diccionario.
respuesta = requests.get(url, params=parametros, timeout=30)
respuesta.raise_for_status()
diarios = respuesta.json()["daily"]

# Abro el fichero en modo escritura ("w") y escribo una línea por día.
with open("temperaturas.csv", "w", encoding="utf-8") as f:
    # Primera línea: los encabezados (nombres de las columnas).
    f.write("fecha,media,maxima,minima\n")
    # zip junta las 4 listas por posición: el día 0 con sus 3 temperaturas, etc.
    for fecha, media, maxima, minima in zip(diarios["time"],
                                            diarios["temperature_2m_mean"],
                                            diarios["temperature_2m_max"],
                                            diarios["temperature_2m_min"]):
        f.write(f"{fecha},{media},{maxima},{minima}\n")

print("Hecho: temperaturas.csv creado con", len(diarios["time"]), "días")
