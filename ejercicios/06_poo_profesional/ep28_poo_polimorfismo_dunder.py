# Ejemplo 1: Polimorfismo en nomina empresarial
class Fijo:
    def pago(self): return 45000
class Comision:
    def pago(self): return 20000 + 18500
for e in [Fijo(), Comision()]:
    print(f'{type(e).__name__}: RD$ {e.pago():,}')

# Ejemplo 2: Metodos Dunder __str__ y __len__
class Carrito:
    def __init__(self, items): self.items = items
    def __len__(self): return len(self.items)
    def __str__(self): return f'Carrito({len(self)} items)'
c = Carrito(['Laptop', 'Mouse', 'Hub'])
print(c, '| Total articulos:', len(c))
