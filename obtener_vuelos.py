import requests

# == Obtener vuelos en tiempo real desde la API de OpenSky Network ===========


def obtener_vuelos():
    url = (
        "https://opensky-network.org/api/states/all"
        "?lamin=14.5&lomin=-117.1&lamax=32.7&lomax=-86.7"
    )
    respuesta = requests.get(url, timeout=10)
    if respuesta.status_code == 200:
        datos = respuesta.json()
        vuelos = datos.get("states") or []
        return vuelos
    else:
        raise requests.exceptions.HTTPError(f"Error al obtener los vuelos: {respuesta.status_code}")


def procesar_vuelo(estado):

    if estado[9] is None:
        velocidad = 0
    else:
        velocidad = round(estado[9] * 3.6)  # Convertir de m/s a km/h

    if estado[7] is None:
        altitud = 0
    else:
        altitud = round(estado[7])  # Altitud en metros

    if estado[1] is None or estado[1].strip() == "":
        callsign = "N/D"
    else:
        callsign = estado[1].strip()

    if estado[14] is None:
        squawk = "N/D"
    else:
        squawk = estado[14]

    vuelo = {
        "icao24": estado[0],
        "callsign": callsign,
        "pais": estado[2],
        "altitud": altitud,
        "velocidad": velocidad,
        "codigo squawk": squawk
    }

    return vuelo
