import requests
# Ejemplo 1: Peticion GET (leer datos de API publica)
url = 'https://jsonplaceholder.typicode.com/users/1'
resp = requests.get(url, timeout=10)
resp.raise_for_status()  # Valida codigo HTTP 200 OK
usuario = resp.json()
print(f'GET {resp.status_code}: {usuario["name"]} ({usuario["email"]})')

# Ejemplo 2: Peticion POST (crear nuevo registro en servidor)
post_url = 'https://jsonplaceholder.typicode.com/posts'
payload = {'title': 'Curso Python 3.14', 'userId': 1}
creado = requests.post(post_url, json=payload, timeout=10)
print(f'POST {creado.status_code}: ID creado #{creado.json()["id"]}')
