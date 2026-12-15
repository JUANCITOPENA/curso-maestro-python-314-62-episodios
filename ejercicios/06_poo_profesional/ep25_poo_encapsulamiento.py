# Ejemplo 1: Encapsulamiento con @property y setter
class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.__precio = precio
    @property
    def precio(self): return self.__precio
    @precio.setter
    def precio(self, valor):
        if valor <= 0: raise ValueError('Precio invalido')
        self.__precio = valor

# Ejemplo 2: Validacion real protegiendo el negocio
p = Producto('Monitor 4K', 18000)
p.precio = 19500
print(f'{p.nombre} -> RD$ {p.precio:,}')
