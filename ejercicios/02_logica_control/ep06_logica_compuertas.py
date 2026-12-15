# Ejemplo 1: Login real con compuerta AND
usuario_ok = True
clave_ok = True
cuenta_activa = True
acceso = usuario_ok and clave_ok and cuenta_activa
print(f'Login aprobado: {acceso}')

# Ejemplo 2: Acceso OR y bloqueo NOT
es_admin = False
es_invitado = True
bloqueada = False
puede_entrar = (es_admin or es_invitado) and not bloqueada
print(f'Acceso al panel: {puede_entrar}')
print(f'Estado inverso bloqueo: {not bloqueada}')
