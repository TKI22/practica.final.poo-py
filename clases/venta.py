from datetime import datetime

class Venta:
    def __init__(self, clientes, lista_productos):
        self.clientes = clientes
        self.lista_productos = lista_productos
        self.fecha = datetime.now()
        self.total = self.calcular_total()


    def calcular_total(self):
        return sum(producto.precio for producto in self.lista_productos)
    
    def registrar_venta(self):
        self.clientes.registrar_compra(self)
        return f"Venta registrada: {self.mostrar_informacion()}"
    
    def mostrar_informacion(self):
        prodcutos = ", ".join([producto.nombre for producto in self.lista_productos])
        return f"Cliente:{self.clientes.nombre}, Productos {prodcutos}, Total: {self.total}"