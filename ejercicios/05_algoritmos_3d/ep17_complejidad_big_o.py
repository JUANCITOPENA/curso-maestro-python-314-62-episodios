# Ejemplo 1: O(1) Constante vs O(n) Lineal
datos = list(range(1, 1001))
primero = datos[0]  # O(1): siempre 1 paso
pasos_n = 0
for x in datos: pasos_n += 1  # O(n): 1000 pasos
print(f'O(1) pasos: 1 | O(n) pasos: {pasos_n}')

# Ejemplo 2: Duplicados O(n^2) vs O(n) con set
ids = [10, 20, 30, 20, 40]
vistos, dups = set(), []
for i in ids:
    if i in vistos: dups.append(i)
    else: vistos.add(i)
print(f'Duplicados hallados en O(n): {dups}')
