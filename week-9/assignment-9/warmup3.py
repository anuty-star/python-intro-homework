import requests
import os

url = "https://api.restcountries.com/countries/v5?region=Europe&response_fields=names.common,population&limit=10"

API_KEY = os.getenv("RESTCOUNTRIES_API_KEY")

headers = {
    "Authorization": f"Bearer {API_KEY}"
}

response = requests.get(url, headers=headers)

data = response.json()
countries = data["data"]["objects"]

for item in countries[:10]:
    print(item["names"]["common"])
