# Ejemplo 1: Cajero de Banco real
saldo = 15000
retiro = 12000
if retiro > 20000:
    print('Excede limite diario')
elif retiro <= saldo:
    saldo -= retiro
    print(f'Retiro OK | Saldo: RD$ {saldo}')
else:
    print('Fondos insuficientes')

# Ejemplo 2: Clasificador de calificaciones
nota = 87
if nota >= 90: letra = 'A'
elif nota >= 80: letra = 'B'
elif nota >= 70: letra = 'C'
else: letra = 'F'
print(f'Nota {nota} -> Calificacion: {letra}')
