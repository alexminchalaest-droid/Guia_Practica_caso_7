from modelo import Ferreteria
from vista import VistaFerreteria


class ControladorFerreteria:
    def __init__(self):
        self.modelo = Ferreteria()
        self.vista = VistaFerreteria()

    def iniciar(self):
        while True:
            self.vista.mostrar_menu()
            opcion = input("Opcion: ")

            try:
                if opcion == "1":
                    nombre, precio, stock = self.vista.pedir_producto()
                    producto = self.modelo.registrar(nombre, precio, stock)
                    print(f"Producto registrado con codigo {producto.codigo}.")
                elif opcion == "2":
                    self.vista.mostrar_productos(self.modelo.productos)
                elif opcion == "8":
                    print("")
                    break
                else:
                    print("Opcion pendiente o no valida.")
            except ValueError as error:
                print(f"Error: {error}")
