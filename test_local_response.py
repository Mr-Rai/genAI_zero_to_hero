import requests
import json

res = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "phi3:latest",
        "prompt": "Hi, how are you doing today?",
    }
)

print(res.text)
print(res.status_code)

# print(res.json())
# print(res.json().keys())
# print(res.json()["response"])
# print(res.json()["response"])
