# Ejemplo 1: Carrito de compras mutable (list)
carrito = ['Laptop', 'Mouse', 'Teclado']
carrito.append('Monitor')
carrito.remove('Mouse')
print(f'Carrito ({len(carrito)}): {carrito}')
print(f'Top 2 items: {carrito[0:2]}')

# Ejemplo 2: Coordenadas GPS inmutables (tuple)
santo_domingo = (18.4861, -69.9312)
lat, lon = santo_domingo
print(f'Latitud: {lat} | Longitud: {lon}')
print(f'Tipo seguro: {type(santo_domingo).__name__}')
