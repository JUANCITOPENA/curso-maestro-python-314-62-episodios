# Ejemplo 1: Herencia de Vehiculos con super()
class Vehiculo:
    def __init__(self, marca): self.marca = marca
class AutoElectrico(Vehiculo):
    def __init__(self, marca, bateria):
        super().__init__(marca)
        self.bateria = bateria
ev = AutoElectrico('Tesla', 82)
print(f'{ev.marca} | Bateria: {ev.bateria} kWh')

# Ejemplo 2: Herencia bancaria Cuenta -> Ahorro
class Cuenta:
    def __init__(self, saldo): self.saldo = saldo
class CuentaAhorro(Cuenta):
    def sumar_interes(self): self.saldo *= 1.06
c = CuentaAhorro(20000); c.sumar_interes()
print(f'Ahorro + 6%: RD$ {c.saldo:,.0f}')
