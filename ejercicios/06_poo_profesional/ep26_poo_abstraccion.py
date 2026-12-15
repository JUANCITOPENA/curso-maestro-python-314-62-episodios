from abc import ABC, abstractmethod
# Ejemplo 1: Contrato abstracto PasarelaPago
class PasarelaPago(ABC):
    @abstractmethod
    def cobrar(self, monto: float) -> str: pass

# Ejemplo 2: Implementaciones reales Stripe y PayPal
class Stripe(PasarelaPago):
    def cobrar(self, m): return f'Stripe cobro US$ {m:.2f}'
class PayPal(PasarelaPago):
    def cobrar(self, m): return f'PayPal cobro US$ {m:.2f}'

for p in [Stripe(), PayPal()]:
    print(p.cobrar(49.99))
