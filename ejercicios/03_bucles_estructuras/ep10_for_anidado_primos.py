# Ejemplo 1: Detector de numeros primos (2 al 15)
primos = []
for n in range(2, 16):
    es_primo = True
    for d in range(2, n):
        if n % d == 0:
            es_primo = False
            break
    if es_primo: primos.append(n)
print(f'Primos hallados: {primos}')

# Ejemplo 2: Tablas de multiplicar del 1 al 3
for tabla in range(1, 4):
    fila = [f'{tabla}x{i}={tabla*i}' for i in range(1, 4)]
    print(f'Tabla {tabla}: ' + ' | '.join(fila))
