import requests
url = "http://api.agify.io/?name=michael"
response = requests.get(url)
data = response.json()
print("Name:", data["name"])
print("pridicted age:", data["age"])
print("Birthday:", data.get("birthday", "not available"))