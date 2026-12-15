# Ejemplo 1: Funcion con parametro por defecto
def calcular_factura(subtotal, itbis=0.18):
    impuesto = subtotal * itbis
    return subtotal + impuesto

total1 = calcular_factura(1000)
total2 = calcular_factura(1000, itbis=0.10)
print(f'Normal: RD$ {total1:.2f} | Esp: RD$ {total2:.2f}')

# Ejemplo 2: Scope Global vs Local (Conversor)
TASA_USD = 60.50
def convertir_a_usd(pesos):
    dolares = pesos / TASA_USD
    return round(dolares, 2)
print(f'RD$ 6,050 = US$ {convertir_a_usd(6050)}')
