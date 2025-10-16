import requests

response = requests.get("https://api.github.com")

print("Статус-код:", response.status_code)
print("Тип данных:", response.headers.get("Content-Type"))
print("Тело ответа (первые 200 символов):")
print(response.text[:200])
