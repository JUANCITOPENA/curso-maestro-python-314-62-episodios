# Ejemplo 1: 3 intentos de PIN con while y break
pin_real, intentos = '1234', 0
pruebas = ['0000', '1234']
while intentos < 3:
    clave = pruebas[intentos]
    intentos += 1
    if clave == pin_real:
        print(f'Acceso OK en intento {intentos}')
        break

# Ejemplo 2: Menu estilo do-while (while True)
opciones = ['1', '0']
idx = 0
while True:
    op = opciones[idx]; idx += 1
    if op == '0': print('Saliendo...'); break
    print(f'Ejecutando opcion {op}')
