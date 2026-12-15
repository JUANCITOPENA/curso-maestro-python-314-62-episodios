# Ejemplo 1: Clase Producto con metodo de negocio
class Producto:
    def __init__(self, nombre, precio):
        self.nombre, self.precio = nombre, precio
    def aplicar_descuento(self, pct):
        self.precio *= (1 - pct)
p1 = Producto('Laptop', 50000)
p1.aplicar_descuento(0.10)
print(f'{p1.nombre} con 10% off: RD$ {p1.precio:,.0f}')

# Ejemplo 2: Encapsulamiento con __saldo privado
class CuentaBancaria:
    def __init__(self, saldo): self.__saldo = saldo
    def depositar(self, m):
        if m > 0: self.__saldo += m
    def ver_saldo(self): return self.__saldo
cta = CuentaBancaria(10000); cta.depositar(2500)
print(f'Saldo protegido: RD$ {cta.ver_saldo():,}')
