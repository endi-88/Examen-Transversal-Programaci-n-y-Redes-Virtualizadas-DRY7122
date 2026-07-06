import requests

API_KEY = input("Ingrese su API Key de GraphHopper: ").strip()
MAIN_API = "https://graphhopper.com/api/1"

def obtener_coordenadas(ciudad):
    url = f"{MAIN_API}/geocode"
    parametros = {
        "q": ciudad,
        "limit": 1,
        "locale": "es",
        "key": API_KEY
    }

    respuesta = requests.get(url, params=parametros)

    if respuesta.status_code != 200:
        return None
    datos = respuesta.json()
    if len(datos["hits"]) == 0:
        return None
    lat = datos["hits"][0]["point"]["lat"]
    lon = datos["hits"][0]["point"]["lng"]

    return lat, lon

while True:
    print("\n======================================")
    print(" CALCULADORA DE RUTAS ")
    print("======================================")
    print("Escriba 's' para salir.\n")

    origen = input("Ciudad de origen: ")

    if origen.lower() == "s":
        print("Programa finalizado.")
        break

    destino = input("Ciudad de destino: ")

    if destino.lower() == "s":
        print("Programa finalizado.")
        break

    print("\nSeleccione medio de transporte")
    print("1. Automóvil")
    print("2. Bicicleta")
    print("3. Caminando")

    opcion = input("Opción: ")

    perfiles = {
        "1": "car",
        "2": "bike",
        "3": "foot"
    }
    if opcion not in perfiles:
        print("Opción inválida.")
        continue

    profile = perfiles[opcion]

    coord_origen = obtener_coordenadas(origen)
    coord_destino = obtener_coordenadas(destino)

    if coord_origen is None:
        print("\nNo se encontró la ciudad de origen.")
        continue

    if coord_destino is None:
        print("\nNo se encontró la ciudad de destino.")
        continue

    lat1, lon1 = coord_origen
    lat2, lon2 = coord_destino

    url = f"{MAIN_API}/route"

    parametros = {
        "point": [f"{lat1},{lon1}", f"{lat2},{lon2}"],
        "profile": profile,
        "instructions": "true",
        "locale": "es",
        "calc_points": "true",
        "key": API_KEY
    }

    respuesta = requests.get(url, params=parametros)

    if respuesta.status_code != 200:
        print("\nError al consultar GraphHopper.")
        continue

    datos = respuesta.json()

    if "paths" not in datos:
        print("\nNo fue posible calcular la ruta.")
        continue

    ruta = datos["paths"][0]

    distancia_km = ruta["distance"] / 1000
    distancia_millas = distancia_km * 0.621371

    tiempo = ruta["time"] / 1000

    horas = int(tiempo // 3600)
    minutos = int((tiempo % 3600) // 60)

    print("\n======================================")
    print("RESULTADO")
    print("======================================")

    print("Origen :", origen.title())
    print("Destino:", destino.title())

    print("\nDistancia")

    print(f"Kilómetros : {distancia_km:.2f} km")
    print(f"Millas     : {distancia_millas:.2f} mi")

    print(f"\nDuración: {horas} horas {minutos} minutos")

    print("\nNarrativa del viaje")
    print("--------------------------------------")

    for paso in ruta["instructions"]:
        print("•", paso["text"])

    print("======================================")
