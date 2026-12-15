# Ejemplo 1: Principio SRP (Responsabilidad Unica)
class Factura:
    def __init__(self, total): self.total = total
class FacturaPrinter:
    def imprimir(self, f): print(f'Factura RD$ {f.total:,}')

# Ejemplo 2: Composicion (Pedido tiene Cliente + Items)
class Cliente:
    def __init__(self, nombre): self.nombre = nombre
class Pedido:
    def __init__(self, cli, total):
        self.cli, self.total = cli, total
p = Pedido(Cliente('Juancito'), 8500)
FacturaPrinter().imprimir(Factura(p.total))
print(f'Cliente del pedido: {p.cli.nombre}')
