# Ejemplo 1: Registro interactivo con int()
nombre = input('Tu nombre: ')
edad_txt = input('Tu edad: ')
edad = int(edad_txt)
print('Hola', nombre, sep=' -> ')
print(f'En 5 anios tendras {edad + 5} anios')

# Ejemplo 2: Cotizador rapido con float()
precio = float(input('Precio unitario: '))
cantidad = int(input('Cantidad: '))
subtotal = precio * cantidad
itbis = subtotal * 0.18
total = subtotal + itbis
print(f'Subtotal: RD$ {subtotal:,.2f}')
print(f'Total + ITBIS: RD$ {total:,.2f}')
