from clases.cliente import Cliente
from clases.inventario import Inventario
from clases.mascota import Gato, Perro
from clases.producto import Producto
from clases.venta import Venta


def registrar_mascota():
    # .strip().lower() ayuda a limpiar lo que escribe el usuario (quita espacios y pone minúsculas)
    tipo = input("Ingrese el tipo de mascota (Gato/Perro): ").strip().lower()
    nombre = input("Ingrese el nombre de la mascota: ")
    edad = int(input("Ingrese la edad de la mascota: "))
    salud = input("Estado de salud de la mascota: ")
    precio = float(input("Precio de atención de la mascota: "))

    if tipo == "perro":
        raza = input("Ingrese la raza del perro: ")
        nivel_de_energia = input("Nivel de energía del perro: ")
        # Retornamos la instancia de la clase Perro
        mascota = Perro(nombre, edad, salud, precio, raza, nivel_de_energia)

    elif tipo == "gato":
        raza = input("Ingrese la raza del gato: ")
        independencia = input("Nivel de independencia del gato: ")
        # Retornamos la instancia de la clase Gato
        mascota = Gato(nombre, edad, salud, precio, raza, independencia)
    else:
        print("Tipo de mascota no reconocido")
        return
    return mascota


def registrar_cliente():
    nombre = input("Nombre del cliente: ")
    direccion = input("Dirección del cliente: ")
    telefono = input("Teléfono del cliente: ")
    # Creamos el objeto Cliente
    cliente = Cliente(nombre, direccion, telefono)
    return cliente


def registrar_producto():
    nombre = input("Nombre del producto: ")
    categoria = input("Categoría del producto: ")
    precio = float(input("Precio del producto: "))
    cantidad = int(input("Cantidad de producto: "))
    producto = Producto(nombre, categoria, precio, cantidad)
    return producto


def registrar_venta(clientes, inventario):
    nombre_cliente = input("Nombre del cliente: ")
    # Buscamos al cliente en la lista usando una expresión generadora
    cliente = next((c for c in clientes if c.nombre == nombre_cliente), None)
    if not cliente:
        print("Cliente no encontrado")
        return

    productos = [] # Lista temporal para esta venta específica
    while True:
        nombre_producto = input("Nombre del producto (deje vacío para finalizar): ")
        if not nombre_producto:
            break
        # Buscamos el producto en el inventario real
        producto = next(
            (p for p in inventario.lista_de_productos if p.nombre == nombre_producto),
            None,
        )
        if producto:
            productos.append(producto)
        else:
            print("Producto no encontrado")
    if productos:
        venta = Venta(cliente, productos)
        venta.registrar_venta() # Esto guarda la venta en el historial del cliente
        print("La venta ha sido registrada con éxito.")
    else:
        print("No se han registrado productos para la venta.")


def mostrar_menu():
    print("\n --- Menú de gestión de Patas Felices ---")
    print("1. Registrar Mascota")
    print("2. Registrar Cliente")
    print("3. Registrar Producto")
    print("4. Registrar Venta")
    print("5. Mostrar información acerca de Mascotas")
    print("6. Mostrar información acerca de Clientes")
    print("7. Mostrar información acerca de Productos")
    print("8. Generar alerta de inventario")
    print("9. Salir")

# --- Función Principal (Main Loop) ---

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
                print("Mascota registrada con éxito.")
        elif opcion == "2":
            cliente = registrar_cliente()
            if cliente:
                clientes.append(cliente)
                print("Cliente registrado con éxito.")
        elif opcion == "3":
            producto = registrar_producto()
            if producto:
                inventario.agregar_producto(producto)
                print("Producto registrado con éxito.")
        elif opcion == "4":
            registrar_venta(clientes, inventario)
        elif opcion == "5":
            for mascota in mascotas:
                print(mascota.mostrar_informacion())
                # Verificamos si es perro o gato para mostrar sus datos extra
                if isinstance(mascota, Perro) or isinstance(mascota, Gato):
                    print(mascota.mostrar_caracteristicas())
        elif opcion == "6":
            for cliente in clientes:
                print(cliente.mostrar_informacion())
        elif opcion == "7":
            for producto in inventario.lista_de_productos:
                print(producto.mostrar_informacion())
        elif opcion == "8":
            umbral_minimo = int(input("Ingrese el umbral mínimo del inventario: "))
            print(inventario.generar_alerta(umbral_minimo))
        elif opcion == "9":
            print("Saliendo del sistema. Gracias por usar Patas Felices App.")
            break
        else:
            print("Opción no válida. Intente nuevamente.")


if __name__ == "__main__":
    main()