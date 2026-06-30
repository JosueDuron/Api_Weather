import requests

def obtener_clima(latitud, longitud):
    url = f"https://api.open-meteo.com/v1/forecast?latitude={latitud}&longitude={longitud}&current=temperature_2m,relative_humidity_2m,wind_speed_10m&timezone=auto"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return data.get("current", {})
        return {}
    except Exception:
        return {}