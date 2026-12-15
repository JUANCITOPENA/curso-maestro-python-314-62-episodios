# Ejemplo 1: Numeros pares y suma con range()
suma_pares = 0
for num in range(2, 11, 2):
    suma_pares += num
    print(f'Par: {num} | Acumulado: {suma_pares}')

# Ejemplo 2: Foreach en clientes y tabla del 5
clientes = ['Ana', 'Luis', 'Maria']
for cli in clientes:
    print(f'Enviando factura a {cli}')

for i in range(1, 5):
    print(f'5 x {i} = {5 * i}')
