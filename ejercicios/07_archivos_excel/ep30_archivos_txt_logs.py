from datetime import datetime
# Ejemplo 1: Funcion profesional para guardar logs
def registrar_log(nivel: str, evento: str):
    hora = datetime.now().strftime('%H:%M:%S')
    with open('sistema.log', 'a', encoding='utf-8') as f:
        f.write(f'[{hora}] [{nivel}] {evento}\n')

registrar_log('INFO', 'Sistema iniciado correctamente')
registrar_log('OK',   'Usuario Juancito inicio sesion')
registrar_log('OK',   'Factura #1042 emitida: RD$ 5,400')
registrar_log('WARN', 'Stock bajo en Aceite Crisol')

# Ejemplo 2: Leer y auditar el archivo guardado
with open('sistema.log', 'r', encoding='utf-8') as f:
    lineas = f.readlines()
print(f'Total de eventos auditados: {len(lineas)}')
