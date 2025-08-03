import requests

data = {"url": "https://example.com"}
response = requests.post("http://127.0.0.1:5000/api/shorten", json=data)

print(response.json())
