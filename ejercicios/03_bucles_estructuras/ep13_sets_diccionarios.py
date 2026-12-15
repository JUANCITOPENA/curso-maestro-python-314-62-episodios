# Ejemplo 1: Eliminar duplicados con set
correos = ['a@x.com', 'b@x.com', 'a@x.com']
unicos = set(correos)
vip = {'b@x.com', 'c@x.com'}
print(f'Sin duplicados: {unicos}')
print(f'En ambos grupos: {unicos & vip}')

# Ejemplo 2: Catalogo clave-valor con dict
catalogo = {'Laptop': 45000, 'Mouse': 1200}
catalogo['Teclado'] = 2800
for prod, precio in catalogo.items():
    print(f'{prod} -> RD$ {precio:,}')
