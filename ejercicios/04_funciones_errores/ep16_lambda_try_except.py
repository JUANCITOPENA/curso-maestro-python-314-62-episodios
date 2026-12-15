# Ejemplo 1: *args para sumar y lambda para ordenar
def sumar_ventas(*montos):
    return sum(montos)
print(f'Total ventas: RD$ {sumar_ventas(500, 1200, 800)}')
prods = [('Mouse', 900), ('Laptop', 45000), ('USB', 400)]
ordenados = sorted(prods, key=lambda item: item[1])
print(f'Por precio: {ordenados}')

# Ejemplo 2: Division segura con try / except
def dividir_seguro(a, b):
    try:
        return round(a / b, 2)
    except ZeroDivisionError:
        return 'Error: no se divide entre cero'
print(dividir_seguro(100, 4), '|', dividir_seguro(100, 0))
