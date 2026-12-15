# Ejemplo 1: Facturacion con IF anidado
stock = 5
credito_ok = True
if stock > 0:
    if credito_ok:
        print('Factura APROBADA y despachada')
    else:
        print('Rechazada: cliente sin credito')
else:
    print('Rechazada: sin inventario')

# Ejemplo 2: Estados de pedido con match-case
estado = 'Despachado'
match estado:
    case 'Pendiente': print('Preparando paquete')
    case 'Despachado': print('En ruta hacia cliente')
    case 'Entregado': print('Pedido completado')
    case _: print('Estado desconocido')
