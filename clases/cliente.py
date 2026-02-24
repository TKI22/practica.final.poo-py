class Cliente:
    def __init__(self, nombre, direccion, telefono):
        self.nombre = nombre
        self.direccion = direccion
        self.telefono = telefono
        self.historial_compras = []

    def acutalizar_info(self, direccion= None, telefono=None):
        if direccion:
            self.direccion = direccion
        if telefono:
            self.telefono = direccion

    def registrar_compra(self, compra):        #TOMAR EN CUENTA
        self.historial_compras.append(compra)

    def mostrar_informacion(self):
        return f"Cliente: {self.nombre}, Direccion: {self.direccion}, Teléfono: {self.telefono}"
    