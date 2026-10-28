import requests

endpoint = "http://127.0.0.1:8000/healthy"
response = requests.get(endpoint)
print(response)

data = response.json()
print(data)

status_code = response.status_code
print(status_code)