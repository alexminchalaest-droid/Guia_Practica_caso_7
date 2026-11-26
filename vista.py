class VistaFerreteria:
    def mostrar_menu(self):
        print("Ferreteria El Vado")
        print("1. Registrar producto")
        print("2. Mostrar productos")

    def pedir_producto(self):
        nombre = input("Nombre: ")
        precio = float(input("Precio: "))
        stock = int(input("Stock: "))
        return nombre, precio, stock

    def mostrar_productos(self, productos):
        for producto in productos:
            print(
                f"{producto.codigo} | {producto.nombre} | "
                f"${producto.precio:.2f} | stock: {producto.stock}"
            )
