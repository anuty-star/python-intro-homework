import requests
url = "https://api.agify.io/?name=michael"
response = requests.get(url)
print("status code:", response.status_code)
print("Response:", response.json())