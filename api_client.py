import requests

GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"

CODIGOS_CLIMA = {
    0: "Despejado",
    1: "Mayormente despejado",
    2: "Parcialmente nublado",
    3: "Nublado",
    45: "Niebla",
    48: "Niebla con escarcha",
    51: "Llovizna ligera",
    53: "Llovizna moderada",
    55: "Llovizna densa",
    61: "Lluvia ligera",
    63: "Lluvia moderada",
    65: "Lluvia fuerte",
    71: "Nieve ligera",
    73: "Nieve moderada",
    75: "Nieve fuerte",
    80: "Chubascos ligeros",
    81: "Chubascos moderados",
    82: "Chubascos violentos",
    95: "Tormenta",
    96: "Tormenta con granizo",
    99: "Tormenta con granizo fuerte",
}


def describir_clima(codigo):
    return CODIGOS_CLIMA.get(codigo, "Desconocido")


def buscar_ciudad(nombre):
    params = {"name": nombre, "count": 5, "language": "es", "format": "json"}
    response = requests.get(GEO_URL, params=params, timeout=10)

    if response.status_code == 200:
        return response.json().get("results", [])
    else:
        return []


def obtener_clima(latitud, longitud):
    params = {
        "latitude": latitud,
        "longitude": longitud,
        "current": "temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m",
        "hourly": "temperature_2m",
        "daily": "weather_code,temperature_2m_max,temperature_2m_min,precipitation_sum",
        "timezone": "auto",
        "forecast_days": 7,
    }
    response = requests.get(FORECAST_URL, params=params, timeout=10)

    if response.status_code == 200:
        return response.json()
    else:
        return {}
