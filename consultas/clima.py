import requests

API_KEY = "280bf315ffb15dd39febb0d7fd3adeca"

def buscar_clima(cidade, pais="BR"):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={cidade},{pais}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    return None