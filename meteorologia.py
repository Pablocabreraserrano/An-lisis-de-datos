# ============================================================
# RETO 1 - Análisis de datos meteorológicos de Jaén (enero 2025)
# Datos: API de Open-Meteo. Cada fase tiene un título y, debajo
# de cada parte, un comentario explicando lo que he hecho.
# ============================================================

# Fase 1 -> Explorar la API: se hizo en el navegador, abriendo el enlace de
# la guía y leyendo la respuesta JSON (respuestas en 'preguntas fase 1.md').

import requests
# import requests saca la biblioteca que permite pedir datos a una página de Internet.
print("\n--- Fase 2 -> Realiza una petición desde Python ---")
url = "https://archive-api.open-meteo.com/v1/archive"

parametros = {
"latitude": 37.7796,
"longitude": -3.7849,
"start_date": "2025-01-01",
"end_date": "2025-01-31",
"daily": "temperature_2m_mean,temperature_2m_max,temperature_2m_min",
"timezone": "Europe/Madrid",
}

respuesta = requests.get(url, params=parametros, timeout=30)
respuesta.raise_for_status()
datos = respuesta.json()
# url es la dirección de la API y parametros es un diccionario con lo que le pido:
# el lugar (latitud y longitud), las fechas, las temperaturas y la zona horaria.
# requests.get() hace la petición (GET = pedir datos), timeout=30 es el tiempo máximo
# de espera, raise_for_status() para el programa si hay un error (por ejemplo 404 o 429)
# y .json() convierte la respuesta (texto JSON) en un diccionario de Python: datos.

print("\n--- Fase 3 -> Explora la estructura de los datos ---")
print(datos.keys())
diarios = datos["daily"]
print(diarios.keys())
print(datos["latitude"], datos["longitude"])
print(datos["daily_units"])
# .keys() muestra las claves (las etiquetas de los cajones) del diccionario.
# Guardo el cajón 'daily' en la variable diarios: tiene las fechas y las temperaturas.
# La latitud y longitud que devuelve la API no son exactamente las que pedí, porque
# da los datos de la casilla de su cuadrícula más cercana. Las unidades son °C.

# Fase 3 -> 4. ¿Qué tipos de dato devuelven type(datos['daily']) , type(datos['daily']['time']) y
print(type(datos['daily']))
print(type(datos['daily']['time']))
print(type(datos['daily']['temperature_2m_mean']))
# daily es un diccionario, y dentro tiene listas: una con las fechas y otras con las temperaturas.

# Fase 3 -> 6. Comprueba que las listas de fechas, temperaturas medias, máximas y mínimas tienen la misma longitud. ¿Por qué deben coincidir?
print(len(datos['daily']['time']))
print(len(datos['daily']['temperature_2m_mean']))
# Las cuatro listas deben tener la misma longitud porque cada fecha tiene que ir con su temperatura media, máxima y mínima. Si una lista tuviera menos elementos, los datos dejan de cuadrar con su día.

# Fase 3 -> 7. Muestra la primera fecha, la temperatura media del primer día y la máxima del último.
print("Primera fecha:", diarios["time"][0])
print("Temperatura media del primer día:", diarios["temperature_2m_mean"][0])
print("Temperatura máxima del último día:", diarios["temperature_2m_max"][-1])
# Con el índice [0] cojo el primer elemento de una lista y con [-1] el último.

# Fase 3 -> 9. ¿Cómo comprobarías si una clave está presente antes de utilizarla?
if "lluvia" in datos:
    print("Hay datos diarios")
else:
    print("No hay datos diarios")
# Para comprobar si una clave está presente uso el operador in, por ejemplo if "daily" in datos:. Si la clave existe, puedo usarla sin problema. Si no existe y la uso igualmente, Python da un error KeyError.

print("\n--- Fase 4 -> Calcula estadísticas con las temperaturas ---")
temperaturas = datos['daily']["temperature_2m_mean"]
print(temperaturas)

print("Suma:", sum(temperaturas))
print("Media:", sum(temperaturas) / len(temperaturas))
print("Máxima:", max(temperaturas))
print("Mínima:", min(temperaturas))
# Guardo las temperaturas medias en una lista y calculo la suma, la media
# (suma entre el número de días), la máxima y la mínima.

# Fase 4 -> 1. ¿Cuáles son las cinco primeras y las cinco últimas temperaturas?
print(temperaturas[0:5])
print(temperaturas[-5:])
# Con slicing: [0:5] coge las 5 primeras y [-5:] las 5 últimas.

# Fase 4 -> 2. ¿Cuántos valores contiene la lista?
print(len(temperaturas))
# len() cuenta cuántos elementos tiene la lista: 31, uno por cada día de enero.

# Fase 4 -> 3. ¿Cuál es la diferencia entre la temperatura más alta y la más baja?
print("Diferencia entre la temperatura máxima y mínima:" , max(temperaturas) - min(temperaturas))
# Restando la máxima menos la mínima obtengo el rango: 10.5 °C.

# Fase 4 -> 4. ¿Cuántos días superaron los 15 °C? ¿Cuántos estuvieron por debajo de 10 °C?
print("Días que superaron los 15 grados:", len([t for t in temperaturas if t > 15]))
print("Días que estuvieron por debajo de 10 grados:", len([t for t in temperaturas if t < 10]))
# Con una comprensión con if filtro las temperaturas y con len() cuento cuántas hay:
# 0 días por encima de 15 °C y 19 días por debajo de 10 °C.

# Fase 4 -> 5. Crea una lista con las temperaturas superiores a 15 °C y otra con temperaturas inferiores a 10 °C.
superiores_15 = [t for t in temperaturas if t > 15]
inferiores_10 = [t for t in temperaturas if t < 10]

print(superiores_15)
print(inferiores_10)
# Guardo las listas filtradas en variables. superiores_15 sale vacía [] porque
# ningún día pasó de 15 °C.

# Fase 4 -> 6. Comprueba si todas las temperaturas son superiores a 0 °C y si alguna supera los 20 °C.
print(any(t > 20 for t in temperaturas))
print(all(t > 0 for t in temperaturas))
# any() pregunta si ALGUNA cumple la condición (False: ninguna supera 20 °C) y all()
# si TODAS la cumplen (True: todas están por encima de 0 °C).

# Fase 4 -> 7. Redondea los valores a un decimal y guarda el resultado en otra lista.
redondeadas = [round(t,1) for t in temperaturas]
print("Redondeadas:", redondeadas)
# round(t, 1) redondea a 1 decimal. La lista sale igual que la original porque
# los datos ya venían con un decimal.

# Fase 4 -> 8. Ordena las temperaturas de menor a mayor sin alterar la lista original.
print(sorted(temperaturas))
# sorted() crea una lista NUEVA ordenada y deja la original sin cambios
# (.sort() ordenaría la misma lista).

# Fase 4 -> 9. Calcula la diferencia entre cada temperatura y la media del periodo. Nos interesa los valores absolutos.
media = sum(temperaturas) / len(temperaturas)
diferencias = [round(t - media, 1) for t in temperaturas]
print("Diferencias con la media:", diferencias)
absolutas = [abs(d) for d in diferencias]
print("Diferencias en valor absoluto:", absolutas)
# Guardo la media en una variable y se la resto a cada temperatura:
# negativo = día por debajo de la media; positivo = día por encima.
# abs() quita el signo: el valor absoluto dice CUÁNTO se aleja cada día de la media.

print("\n--- Fase 5 -> Transforma y filtra datos ---")
# Fase 5 -> 1. Convierte las temperaturas a Fahrenheit.
fahrenheit = [round((t * 9/5) + 32, 1) for t in temperaturas]
print("Temperaturas en Fahrenheit:", fahrenheit)
# Aplico la fórmula F = C × 9 / 5 + 32 a cada temperatura con una comprensión.

# Fase 5 -> 2. Crea listas con temperaturas en dos rangos, un rango con las temperaturas menor o igual a la media y otra como superior a la media, usa las temperaturas en ºC.
hasta_media = [t for t in temperaturas if t <= media]
sobre_media = [t for t in temperaturas if t > media]

print("Temperaturas menor o igual a la media", hasta_media)
print(len(hasta_media))
print("Temperaturas superior a la media", sobre_media)
print(len(sobre_media))
# Divido el mes en dos listas comparando cada temperatura con la media (8.8 °C):
# hasta_media (<=) tiene 17 días y sobre_media (>) tiene 14. 17 + 14 = 31: cada día
# entra en una sola lista. Uso > y no >= para que un día igual a la media no salga en las dos.
# Hay más días por debajo: unos pocos días templados (hasta 14.8 °C) suben la media.

# Fase 5 -> 3. Clasifica cada temperatura como inferior, igual o superior a 15 °C.
clasificacion = [ "inferior" if t < 15 else "igual" if t == 15 else "superior" for t in temperaturas]
print(clasificacion)
# Ternario encadenado: si t < 15 es 'inferior'; si no, si t == 15 es 'igual'; si no,
# 'superior'. Todas salen 'inferior' porque la media más alta del mes fue 14.8 °C.

# Fase 5 -> 4. Crea una lista con los índices de los días cuya temperatura media superó los 15 °C.
indices_15 = [i for i, t in enumerate(temperaturas) if t > 15]
print(indices_15)
# enumerate da a la vez la posición (i) y el valor (t). Me quedo con los índices
# de los días por encima de 15 °C: sale [] (con > 12 saldría [8, 20, 21, 22, 26]).

# Fase 5 -> 5. Construye tuplas con cada temperatura en Celsius y su equivalente en Fahrenheit.
parejas = list(zip(temperaturas, fahrenheit))
print("Parejas (C, F):", parejas)
print("Número de parejas:", len(parejas))
# Otra version
# parejas = [(c, f) for c, f in zip(temperaturas, fahrenheit)]
# zip junta las dos listas como una cremallera: cada tupla es (Celsius, Fahrenheit)
# del mismo día. Hay 31 parejas.

# Fase 5 -> 6. Calcula la variación respecto al día anterior.
variaciones = [round(temperaturas[i] - temperaturas[i-1], 1) for i in range(1, len(temperaturas))]
print("Variaciones día a día:", variaciones)
print("Número de variaciones:", len(variaciones))
# Con range(1, len) empiezo en el segundo día y resto hoy (i) menos ayer (i - 1).
# Salen 30 variaciones porque el día 1 no tiene día anterior.
# Por ejemplo, -5.7 significa que ese día hizo 5.7 grados menos que el anterior.

# Fase 5 -> 7. Define umbrales para clasificar los días como fríos, templados o cálidos y explica tu decisión.
# He elegido 7 °C y 11 °C como umbrales porque así los días se clasifican en los tres grupos (8 fríos, 16 templados y 7 cálidos). Si los umbrales están fuera del rango de temperaturas del mes, todos los días caen en el mismo grupo y la clasificación no sirve.
tipo_dia = ["frío" if t < 7 else "templado" if t < 11 else "cálido" for t in temperaturas]
print("Fríos:", tipo_dia.count("frío"))
print("Templados:", tipo_dia.count("templado"))
print("Cálidos:", tipo_dia.count("cálido"))
# Ternario encadenado con mis umbrales y .count() para contar los días de cada grupo:
# 8 fríos, 16 templados y 7 cálidos.

print("\n--- Fase 6 -> Relaciona cada valor con su fecha ---")
print("\n--- Mostrar un registro completo ---")
registros = {}
for f, med, mx, mn in zip(diarios["time"], diarios["temperature_2m_mean"],
                          diarios["temperature_2m_max"], diarios["temperature_2m_min"]):
    registros[f] = {"media": med, "maxima": mx, "minima": mn}

print("Número de registros:", len(registros))
print("Registro del 1 de enero:", registros["2025-01-01"])
print("Mínima del 1 de enero:", registros["2025-01-01"]["minima"])
# registros es un diccionario (como una agenda): la clave es la fecha y el valor es
# otro diccionario con la media, la máxima y la mínima de ese día.
# zip recorre las 4 listas a la vez y registros[f] = {...} escribe cada día en su fecha.
# Para buscar un día uso su fecha: registros["2025-01-01"].

print("\n--- Localizar el día con la media más alta ---")
dia_mas_calido = max(registros, key=lambda f: registros[f]["media"])
print("Día con la media más alta:", dia_mas_calido, registros[dia_mas_calido])
# max recorre las fechas y, con key=lambda, compara la media de cada fecha.
# Devuelve la fecha ganadora: el 27 de enero (14.8 °C).

print("\n--- Amplitud térmica diaria ---")
for f in registros:
    registros[f]["amplitud"] = round(registros[f]["maxima"] - registros[f]["minima"], 1)

print("1 de enero con amplitud:", registros["2025-01-01"])
# Recorro las fechas y añado a cada día la clave "amplitud": la máxima menos la mínima.

print("\n--- Fase 7 -> Analiza el periodo ---")
def mostrar_estadistica(nombre, lista):
    print("\n---", nombre, "---")
    media = sum(lista) / len(lista)
    print("Media:", round(media, 2))
    print("Maxima:", max(lista))
    print("Minima:", min(lista))
    print("Rango:", round(max(lista) - min(lista), 2))

    ordenadas = sorted(lista)
    centro = len(ordenadas) // 2
    mediana = ordenadas[centro]
    print("Mediana:", mediana)
    cuadrados = [(t - media) ** 2 for t in lista]
    varianza = sum(cuadrados) / len(cuadrados)
    print("Varianza:", round(varianza, 2))
    desviacion = varianza ** 0.5
    print("Desviacion tipica:", round(desviacion, 2))

# Función que recibe una lista y calcula todas las medidas: media, máxima, mínima,
# rango, mediana (el valor del centro al ordenar), varianza (media de las diferencias
# con la media al cuadrado) y desviación típica (raíz cuadrada de la varianza).
# La llamo 3 veces para no repetir código: con las medias, las máximas y las mínimas.

mostrar_estadistica("Medias", diarios["temperature_2m_mean"])
mostrar_estadistica("Máximas", diarios["temperature_2m_max"])
mostrar_estadistica("Mínimas", diarios["temperature_2m_min"])
# La temperatura media del mes fue de 8.8 °C. Es el valor que obtendríamos si todos los días hubieran tenido la misma temperatura. Indica que enero fue un mes frío, como es normal en invierno.
# El día con la media más alta fue el 27 de enero (14.8 °C) y el más frío fue el 14 de enero (4.3 °C).
# Entre el día más frío y el más templado hubo una diferencia de 10.5 grados. Es una diferencia bastante grande para un mes de un solo año.
# Al ordenar los 31 días, el del centro tuvo 8.1 °C: la mitad de los días estuvo por debajo y la otra mitad por encima. Es algo más baja que la media, porque unos pocos días bastante templados (como el 27 de enero, con 14.8 °C) “tiran” de la media hacia arriba, mientras que a la mediana no le afectan tanto.
# Mide cuánto se alejan los días de la media. Como se calcula con cuadrados, sus unidades son “grados al cuadrado” y no se interpreta directamente; para eso usamos la desviación típica.
# De media, los días se alejaron unos 2.8 grados de la temperatura media. Es decir, la mayoría de los días tuvieron una media entre unos 6 y 11,6 °C. No todos los días fueron iguales: hubo rachas frías y templadas.
# Solo hemos analizado un mes de un solo año, así que estas conclusiones describen enero de 2025, pero no sirven para hablar del clima de Jaén en general.
# Comparación: las máximas tuvieron una media de 13.3 °C y las mínimas de 4.7 °C.
# La mínima más baja fue de -1.1 °C: hubo al menos una helada.
# Las mínimas son las que más varían (desviación típica 3.17), porque las noches despejadas se enfrían mucho y las nubladas no tanto.

print("\n--- Fase 8 -> Estudia la evolución temporal ---")
print("\n--- Muestra las temperaturas medias junto con sus fechas ---")
for f in registros:
    print(f, registros[f]["media"])
# Al recorrer un diccionario con for, f toma cada clave (cada fecha) en orden.

print("\n--- Filtra la primera semana y la segunda quincena ---")
fechas = list(registros)
primera_semana = fechas[0:7]
segunda_quincena = fechas[15:]
print("Días de la primera semana:", len(primera_semana))
print("Días de la segunda quincena:", len(segunda_quincena))
print("Empieza:", segunda_quincena[0], "- Termina:", segunda_quincena[-1])
# Un diccionario no tiene posiciones, así que con list(registros) saco una lista
# con las 31 fechas en orden y sobre ella hago el slicing:
# índices 0 a 6 = días 1 a 7; desde el índice 15 = días 16 a 31 (16 días).

print("\n--- Calcula las variaciones entre días consecutivos e identifica el mayor aumento y descenso ---")
for i in range(1, len(fechas)):
    hoy = fechas[i]
    ayer = fechas[i - 1]
    registros[hoy]["variacion"] = round(registros[hoy]["media"] - registros[ayer]["media"], 1)

mayor_subida = max(fechas[1:], key=lambda f: registros[f]["variacion"])
mayor_bajada = min(fechas[1:], key=lambda f: registros[f]["variacion"])
print("Mayor subida:", mayor_subida, registros[mayor_subida]["variacion"])
print("Mayor bajada:", mayor_bajada, registros[mayor_bajada]["variacion"])
# Para cada día (desde el segundo) calculo la media de hoy menos la de ayer y la
# guardo en el día de hoy con la clave "variacion". Uso fechas[1:] porque el día 1
# no tiene día anterior. La mayor subida fue el 21 (+5.3 °C) y la mayor bajada el 28 (-5.7 °C).


print("\n--- Calcula una media móvil de tres días y compárala con los valores originales ---")
medias_moviles = [round(sum(temperaturas[i:i+3]) / 3, 2) for i in range(len(temperaturas) - 2)]
print("Media móvil (3 días):", medias_moviles)
print("Número de ventanas:", len(medias_moviles))
# La media móvil de 3 días es la media de cada día y los dos siguientes.
# La "ventana" de 3 días se mueve de uno en uno, así que hay 31 - 2 = 29 ventanas.
# La media móvil cambia de forma más suave que los valores originales, porque cada valor
# es la media de 3 días. Así se ven mejor las tendencias (subidas y bajadas de varios días)
# y se notan menos los días sueltos.

print("\n--- Divide el periodo en semanas y calcula la media de cada una ---")
for i in range(0, len(temperaturas), 7):
    semana = temperaturas[i:i+7]
    media_semana = sum(semana) / len(semana)
    print("Semana", i // 7 + 1, ":", round(media_semana, 1))
# Divido el mes en trozos de 7 días con range(0, len(temperaturas), 7).
# La última "semana" solo tiene 3 días, por eso divido entre len(semana) y no entre 7.
# La semana más templada fue la 4 (media 11.8 °C) y la más fría la 3 (media 6.9 °C).
# La semana 5 solo tiene 3 días (29, 30 y 31), por eso su media se calcula con len(semana) y no entre 7.

print("\n--- Fase 9 -> Representa los resultados ---")
# Los gráficos de la fase 9 están en el archivo graficos.ipynb (Jupyter Notebook).

print("\n--- Fase 10 -> Controla errores y datos ausentes ---")
print("\n--- Errores de conexión ---")

def pedir_datos(direccion, espera):
    try:
        respuesta = requests.get(direccion, params=parametros, timeout=espera)
        respuesta.raise_for_status()
        print("Petición correcta")
        return respuesta.json()
    except requests.exceptions.Timeout:
        print("Error: la API ha tardado demasiado en responder.")
    except requests.exceptions.ConnectionError:
        print("Error: No hay conexión")
    except requests.exceptions.HTTPError:
        print("Error: El servidor ha devuelto un error.")
    
    return None

# pedir_datos() hace la petición a la API dentro de un try ("intenta esto").
# Si todo va bien, devuelve los datos con .json(). Si algo falla, Python salta
# al except de ese error y enseña un mensaje claro en vez de romperse:
#   - Timeout: la API tarda más de los segundos que pongo en espera.
#   - ConnectionError: no hay internet o la dirección no existe.
#   - HTTPError: el servidor contesta con un error (404, 429...). Lo detecta
#     raise_for_status(), que funciona como un portero.
# Si ha fallado, la función devuelve None ("nada") para saber que no hay datos.
# parametros es el diccionario de la Fase 2 (lugar, fechas y temperaturas que pido).

# Pruebas: la 1ª funciona bien; las otras 3 provocan un error a propósito
# (Timeout por no dar tiempo, HTTPError por dirección mal escrita,
# ConnectionError por una web que no existe) para comprobar cada except.
datos_prueba = pedir_datos(url, 30)
datos_prueba = pedir_datos(url, 0.001)
datos_prueba = pedir_datos(url + "xyz", 30)
datos_prueba = pedir_datos("https://esta-web-no-existe-12345.com", 30)

print("\n--- Datos ausentes ---")
faltan = 0
faltan_max = 0
faltan_min = 0

for t in diarios["temperature_2m_mean"]:
    if t is None:
        faltan = faltan + 1
print("Días sin temperatura media:", faltan)

for t in diarios["temperature_2m_max"]:
    if t is None:
        faltan_max = faltan_max + 1
print("Días sin temperatura máxima:", faltan_max)

for t in diarios["temperature_2m_min"]:
    if t is None:
        faltan_min = faltan_min + 1
print("Días sin temperatura mínima:", faltan_min)

# Un dato ausente aparece en la lista como None. No se puede sumar un número con
# None (da TypeError), así que antes de calcular compruebo si falta alguno.
# Cada contador empieza en 0 y el for recorre los 31 días: el for da 31 vueltas,
# pero solo se entra en el if (y el contador sube 1) cuando el dato es None.
# Con mis datos los tres contadores valen 0: no falta ningún día.

# Si no falta ningún dato en las 3 listas, se puede calcular sin problemas.
if faltan + faltan_max + faltan_min == 0:
    print("Datos completos: se pueden hacer los cálculos.")
else:
    print("Atención: faltan datos. Hay que quitarlos antes de calcular.")
# Sumo los tres contadores: si el total es 0, los datos están completos.
# Si no, aviso de que hay que quitar los None antes de hacer medias, máximos, etc.

print("\n--- Comprobar la clave daily ---")
if "daily" in datos:
    print("La respuesta tiene la clave daily.")
else:
    print("Error: la respuesta no tiene la clave daily.")
# Con 'in' compruebo si la clave daily está dentro del diccionario datos antes de usarla.
# Si no estuviera, datos["daily"] daría KeyError y el programa se pararía.

print("\n--- Comprobar la longitud de las listas ---")
if len(diarios["time"]) == len(diarios["temperature_2m_mean"]) == len(diarios["temperature_2m_max"]) == len(diarios["temperature_2m_min"]):
    print("Las 4 listas tienen la misma longitud:", len(diarios["time"]))
else:
    print("Error: las listas no tienen la misma longitud.")
# len() cuenta los elementos de cada lista y con == encadenados compruebo que las 4 son iguales.
# Deben coincidir porque cada fecha va con su media, su máxima y su mínima (31 días).
# Si una lista tuviera menos elementos, las temperaturas quedarían descolocadas de su día.

# ¿Por qué no cambiar un dato ausente (None) por 0?
# None no significa 0 grados, significa que NO sabemos qué temperatura hizo ese día.
# Si pongo un 0, la mínima pasaría a ser 0 °C (parecería que heló) y la media bajaría,
# como poner un 0 a quien no se presentó a un examen. Las conclusiones serían falsas.
# Lo correcto es quitar los None antes de calcular, o avisar de que faltan datos.


print("\n--- Fase 11 -> Guarda los resultados ---")

import json

with open("registros_enero_2025.json", "w", encoding="utf-8") as f:
    json.dump(registros, f, ensure_ascii=False, indent=4)
print("Guardado registros_enero_2025.json")
# import json saca la herramienta para trabajar con archivos JSON (viene con Python).
# with open(..., "w") abre (o crea) el archivo para escribir; f es el archivo abierto
# y el with lo cierra solo al terminar. json.dump() vuelca el diccionario registros
# dentro del archivo. ensure_ascii=False guarda bien las tildes e indent=4 lo deja ordenado.
# El nombre lleva enero_2025 para que se sepa qué periodo contiene.

with open("registros_enero_2025.json", "r", encoding="utf-8") as f:
    leidos = json.load(f)
print("Leído el 1 de enero:", leidos["2025-01-01"])
# Para leer uso "r" (read) y json.load(), que saca los datos del archivo y me los devuelve:
# por eso los guardo en una variable nueva, leidos.

if leidos == registros:
    print("El JSON coincide con los datos originales.")
else:
    print("El JSON no coincide.")
# Con == comparo los dos diccionarios enteros (todas las fechas y todos los valores).
# Coinciden: lo que guardé en el JSON es igual que los datos originales.

with open("registros_enero_2025.csv", "w", encoding="utf-8") as f:
    f.write("fecha,media,maxima,minima,amplitud\n")
    for fecha in registros:
        r = registros[fecha]
        f.write(f"{fecha},{r['media']},{r['maxima']},{r['minima']},{r['amplitud']}\n")
print("Guardado registros_enero_2025.csv")
# Un CSV es una tabla en texto: una fila por línea y las columnas separadas por comas.
# Primero escribo los encabezados y luego, con el for, una línea por cada fecha.
# f.write() escribe exactamente lo que le doy: el \n del final es el "Enter" que pasa
# a la línea siguiente. Sin él, los 31 días saldrían pegados en una sola línea.
# En el f"..." uso comillas simples dentro (r['media']) para no cerrar el texto antes de tiempo.
# El archivo tiene 32 líneas: 1 de encabezados + 31 días, e incluye la columna de amplitud.

with open("medias_enero_2025.csv", "w", encoding="utf-8") as f:
    f.write("fecha,media\n")
    for fecha in registros:
        r = registros[fecha]
        f.write(f"{fecha},{r['media']}\n")
print("Guardado medias_enero_2025.csv")
# Segundo CSV: el mismo molde pero solo con la fecha y la temperatura media.
# El modo tiene que ser "w" en minúscula: con "W" da ValueError (Python distingue mayúsculas).

# JSON frente a CSV:
# - JSON guarda los datos con la misma forma que un diccionario (fecha -> sus temperaturas),
#   así que al leerlo con json.load() vuelve a ser un diccionario listo para usar en Python.
# - CSV es una tabla sencilla que se abre con Excel y ocupa menos, pero al leerlo todo llega
#   como texto y cada fila tiene que tener las mismas columnas.

print("\n--- Fase 12 -> Compara Jaén, Madrid y Sevilla ---")

ciudades = {
    "Jaén": {"latitud": 37.7796, "longitud": -3.7849},
    "Madrid": {"latitud": 40.4168, "longitud": 	-3.7038},
    "Sevilla": {"latitud": 	37.3891, "longitud": 	-5.9845},
}
print(ciudades["Madrid"])
# ciudades es un diccionario dentro de otro (como registros): la clave es el nombre de la
# ciudad y dentro guardo su latitud y su longitud, que son su "dirección" en el mapa.

medias_ciudades = {}

for nombre in ciudades:
    parametros["latitude"] = ciudades[nombre]["latitud"]
    parametros["longitude"] = ciudades[nombre]["longitud"]
    datos_ciudad = pedir_datos(url, 30)
    medias = datos_ciudad["daily"]["temperature_2m_mean"]
    medias_ciudades[nombre] = round(sum(medias) / len(medias), 1)
    print(nombre, ":", medias_ciudades[nombre], "°C")
# Para cada ciudad cambio la latitud y la longitud de parametros (el diccionario de la Fase 2)
# antes de llamar a pedir_datos(): así la API me da los datos de esa ciudad, como cambiar
# la dirección del GPS. Saco las 31 medias, calculo su media y la guardo en medias_ciudades.
# Jaén sale 8.8 °C, igual que en la Fase 7: eso confirma que el programa está bien.

import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(8, 5))
ax.bar(list(medias_ciudades.keys()), list(medias_ciudades.values()), color=["orange", "green", "red"])
ax.grid()
ax.set(title="Temperatura media - enero 2025",
       xlabel="Ciudades", ylabel="Temperatura media (ºC)")
plt.savefig("medias_ciudades_enero_2025.png")
plt.show()
# Gráfico de barras con el mismo estilo que los de graficos.ipynb (ax, tamaño y cuadrícula).
# keys() son los nombres de las ciudades (eje X) y values() sus medias (altura de las barras).
# El nombre del PNG lleva el periodo, como el JSON y los CSV.

# Conclusiones de la Fase 12:
# - Sevilla fue la más cálida (11.2 °C), Jaén quedó en medio (8.8 °C) y Madrid la más fría (6.6 °C).
# - Entre Sevilla y Madrid hay 4.6 °C de diferencia en la media de enero.
# - Sevilla está más al sur y casi a nivel del mar; Madrid más al norte y a unos 650 m de altura:
#   cuanto más al norte y más alto, más frío. Jaén está en medio en las dos cosas.
# - Limitación: solo es un mes de un año, así que no basta para hablar del clima de cada ciudad.

print("\n--- Fase 13 -> Funciones y pruebas ---")

def calcular_media(lista):
    if len(lista) == 0:
        return None
    return sum(lista) / len(lista)

print(calcular_media([10, 20, 30]))

print(calcular_media([5]))          # un solo valor
print(calcular_media([-2, -4]))     # temperaturas negativas
print(calcular_media([]))           # lista vacía
# Una función es como un electrodoméstico: hace una sola tarea, recibe datos y devuelve
# un resultado con return. calcular_media suma la lista y la divide entre cuántos hay.
# La pruebo con casos que sé calcular de cabeza y con casos límite: un valor (5.0),
# negativos (-3.0) y lista vacía. Con la lista vacía daba ZeroDivisionError (dividir
# entre 0), por eso antes compruebo si está vacía y en ese caso devuelvo None.

def calcular_rango(lista):
    if lista == []:
        return None
    else:
        return max(lista) - min(lista)

print(calcular_rango([10, 20, 30]))
print(calcular_rango([5]))          # un solo valor
print(calcular_rango([-2, -4]))     # temperaturas negativas
print(calcular_rango([]))           # lista vacía
# calcular_rango devuelve el máximo menos el mínimo. lista == [] es otra forma de
# preguntar si está vacía. Resultados: 20, 0 (un solo valor), 2 (-2 - (-4) = 2) y None.

print("Media de enero:", round(calcular_media(diarios["temperature_2m_mean"]), 1))
print("Rango de enero:", calcular_rango(diarios["temperature_2m_mean"]))
# Con los datos reales la media sale 8.8 °C, igual que en las Fases 7 y 12: así compruebo
# que la función está bien. round(..., 1) envuelve el resultado para dejar 1 decimal.
# El rango de las medias es 10.5 °C (de 4.3 a 14.8 °C).

def crear_registros(diarios):
    resultado = {}
    for f, med, mx, mn in zip(diarios["time"], diarios["temperature_2m_mean"], diarios["temperature_2m_max"], diarios["temperature_2m_min"]):
        resultado[f] = {"media": med, "maxima": mx, "minima": mn}
    return resultado

nuevos = crear_registros(diarios)
print("Registros creados:", len(nuevos))
print("1 de enero:", nuevos["2025-01-01"])
# crear_registros mete en una función el código de la Fase 6: recibe los datos de la API
# y devuelve el diccionario fecha -> {media, maxima, minima}. Salen 31 registros.

datos_inventados = {
    "time": ["2025-01-01", "2025-01-02"],
    "temperature_2m_mean": [5, -1],
    "temperature_2m_max": [10, 3],
    "temperature_2m_min": [0, -4],
}
prueba = crear_registros(datos_inventados)
print(prueba)
# Prueba sin depender de la API: me invento 2 días con la misma forma que los datos reales
# (uno con temperaturas negativas) y compruebo que cada fecha queda con sus 3 valores.
