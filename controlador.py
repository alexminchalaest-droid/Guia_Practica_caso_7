class ControladorFerreteria:
    def __init__(self, modelo, vista):
        self.modelo = modelo
        self.vista = vista

    def iniciar(self):
        while True:
            self.vista.mostrar_menu()
            opcion = input("Opcion: ")

            try:
                if opcion == "1":
                    try:
                        nombre, precio, stock = self.vista.pedir_producto()
                        producto = self.modelo.registrar(nombre, precio, stock)
                        print(f"======================== Producto registrado con codigo {producto.codigo} ========================")
                    except ValueError as error:
                        self.vista.mostrar_error(str(error))
                elif opcion == "2":
                    self.vista.mostrar_productos(self.modelo.productos)
                    print(f"======================== Lista mostrada correctamente ========================")
                elif opcion == "3":
                    codigo = self.vista.pedir_codigo()
                    cantidad = self.vista.pedir_cantidad()
                    venta = self.modelo.vender(codigo, cantidad)
                    producto = self.modelo.buscar_por_codigo(codigo)
                    self.vista.mostrar_ventas([venta])
                    print(
                        f"Venta N.º {venta.numero} registrada. "
                        f"Total: ${venta.total:.2f}. "
                        f"Quedan {producto.stock} unidades.")
                elif opcion== "4":
                    try:
                        nombre=self.vista.pedir_nombre()
                        producto=self.modelo.buscar(nombre)
                        self.vista.mostrar_productos(producto)
                        print(f"======================== Productos mostrados correctamente ========================")
                    except ValueError as e:
                        print(f"======================== Error al buscar producto: {e}========================")
                elif opcion == "5":
                    try:
                        numero=self.vista.pedir_numero_venta()
                        venta = self.modelo.anular(numero)
                        print(
                            f"Venta N.º {venta.numero} anulada. "
                            f"Se devolvieron {venta.cantidad} unidades "
                            f"al producto código {venta.codigo_producto}."
                        )
                        self.vista.mostrar_productos(self.modelo.productos)
                    except ValueError as e:
                        print(f"======================== Error al anular la venta: {e} ========================")
                elif opcion == "6":
                    try:
                        self.vista.mostrar_ventas(self.modelo.ventas)
                        print(f"======================== Ventas mostradas correctamente ========================")
                    except ValueError as e:
                        print(f"======================== Error al mostrar las ventas: {e} ========================")
                elif opcion == "7":
                    try:
                        self.vista.mostrar_reporte(self.modelo.reporte())
                    except ValueError as e:
                        print(f"======================== Error al generar reporte {e} ========================")
                elif opcion == "8":
                    self.modelo.guardar()
                    print("Gracias por usar el programa..........")
                    break
                else:
                    print("Opcion pendiente o no valida.")
            except ValueError as error:
                print(f"Error: {error}")
