# interfaz de consola

from clases.cliente import Cliente
from clases.inentario import Inventario
from clases.mascota import Gato, Perro
from clases.producto import Producto
from clases.venta import Venta


def registrar_mascota():
    print("Ingrese los datos de su mascota")
    tipo = input("Tip GATO/PERRO: ").strip().lower()
    nombre = input("Nombre: ")
    edad = int(input("Edad: "))
    salud = input("Estado de salud: ")
    precio = float(input("Precio de Atencion: "))

    if tipo == "perro":
        raza = input("Raza del Perro: ")
        nivel_de_energía = input("Nivel de energia: ")
        mascota = Perro(nombre, edad, salud, precio, raza, nivel_de_energía)

    elif tipo == "gato":
        raza = input("Raza del gato: ")
        independencia = input("Nivel de Independencia: ")
        mascota = Gato(nombre, edad, salud, precio, raza, independencia)
    
    else:
        print("Tipo de mascota no reconocido")
        return
    
    return mascota

def registrar_cliente():
    print("Ingrese los datos del cliente")
    nombre = input("Nombre: ")
    direccion = input("Dirección: ")
    telefono = input("Telefono: ")
    cliente = Cliente(nombre, direccion, telefono)
    return cliente

def registrar_producto():
    print("Registre el producto")
    nombre = input("Nombre: ")
    categoria = input("Categoria: ")
    precio = float(input("Precio: "))
    cantidad = int(input("Cantidad: "))
    producto = Producto(nombre, categoria, precio, cantidad)
    return producto


def registro_ventas(clientes, inventario):
    nombre_cliente = input("Nombre del Cliente: ")
    cliente = next((c for c in clientes if c.nombre == nombre_cliente), None)
    if not cliente:
        print("Cliente no encontrado.")
        return
    
    productos = []

    while True:
        nombre_producto = input("Nombre del producto / DEJAR VACIO PARA TERMINAR")
        if not nombre_producto:
            break
        producto = next((p for p in inventario.lista_de_productos if p.nombre == nombre_producto), None)
        if producto:
            productos.append(producto)

        else:
            print("Producto no encontrado.")

    if producto:
        venta = Venta(cliente, productos)
        venta.registrar_venta()
        print("La venta ha sido registrada con éxito")
    else:
        print("no se han registrado ventas")

def mostrar_menu():
    print("\n --- Menú de gestión de Patas Felices")
    print("1. Registrar Mascota")
    print("2. Registrar Cliente")
    print("3. Registrar Producto")
    print("4. Registrar Venta")
    print("5. Mostrar informacion acerca de Mascotas")
    print("6. Mostrar informacion acerca de Clientes")
    print("7. Mostrar informacion acerca de Productos")
    print("8. Generar alerta de inventario")
    print("9. Salir")

def main():
    mascotas = []
    clientes = []
    
    inventario = Inventario()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            mascota = registrar_mascota()
            if mascota:
                mascotas.append(mascota)
                print("Mascota registrada con éxito")

        elif opcion == "2":
            cliente = registrar_cliente()
            if cliente:
                clientes.append(cliente)
                print("Cliente registrado con éxito")    

        elif opcion == "3":
            producto = registrar_producto()
            if producto:
                inventario.agregar_producto(producto)
                print("Producto creado con éxito")


        elif opcion == "4":
            registro_ventas(clientes, inventario)
        elif opcion == "5":
            for mascota in mascotas:
                print(mascota.mostrar_informacion())
                if isinstance(mascota, Perro) or isinstance(mascota, Gato):
                    print(mascota.mostrar_caracteristica())

        elif opcion == "6":
            for cliente in clientes:
                print(cliente.mostrar_informacion())

        elif opcion == "7":
            for producto in inventario.lista_de_productos:
                print(producto.mostrar_informacion())
                
        elif opcion == "8":
            umbral_minimo = int(input("Ingrese el umbral minimo del inventario: "))
            print(inventario.generar_alerta(umbral_minimo))
        elif opcion == "9":
            print("Saliendo del sistema. Gracias por usar la APP")
            break  
        else:
            print("Opcion no valida.")
            print("Seleccione una de las siguientes opciones 1-9")

if __name__ == "__main__":
    main()