# Ejemplo 1: Ficha de Cliente y funcion type()
nombre = 'Ana Perez'
edad = 29
salario = 48500.75
activo = True
print(type(nombre), type(edad))
print(type(salario), type(activo))

# Ejemplo 2: Ficha de Producto con f-strings
producto = 'Laptop Pro'
precio = 64999.50
unidades = 12
total_inv = precio * unidades
print(f'{producto} -> RD$ {precio:,.2f}')
print(f'Valor en stock: RD$ {total_inv:,.2f}')
