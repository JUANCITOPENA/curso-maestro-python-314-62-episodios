# Ejemplo 1: Mayoria de edad y descuento VIP
edad = 21
compra = 5500.00
es_mayor = edad >= 18
aplica_desc = compra > 5000
print(f'Mayor de edad: {es_mayor}')
print(f'Aplica descuento VIP: {aplica_desc}')

# Ejemplo 2: Validacion de stock y precios
stock = 10
pedido = 12
hay_stock = stock >= pedido
precio_a, precio_b = 1200, 1200
son_iguales = precio_a == precio_b
son_distintos = stock != pedido
print(f'Stock suficiente: {hay_stock}')
print(f'Precios iguales: {son_iguales} | Distintos: {son_distintos}')
