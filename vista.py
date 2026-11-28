class VistaFerreteria:
    def mostrar_menu(self):
        print("FERRETERIA EL VADO")
        print("1. Registrar producto")
        print("2. Mostrar productos")
        print("3. Vender")
        print("4. Buscar por nombre")
        print("5. Anular venta")
        print("6. Mostrar ventas")
        print("7. Reporte general")
        print("8. Salir (guarda los archivos)")

    def pedir_producto(self):
        nombre = input("Nombre: ")
        precio = self.pedir_decimal("Precio: ")
        stock = self.pedir_entero("Stock: ")
        return nombre, precio, stock

    def pedir_codigo(self):
        return self.pedir_entero("Codigo del producto: ")

    def pedir_cantidad(self):
        return self.pedir_entero("Cantidad: ")

    def pedir_nombre(self):
        return input("Nombre que desea buscar: ").strip()

    def pedir_numero_venta(self):
        return self.pedir_entero("Numero de venta: ")

    def pedir_entero(self, mensaje):
        while True:
            try:
                return int(input(mensaje))
            except ValueError:
                self.mostrar_error("Ingrese un numero entero.")

    def pedir_decimal(self, mensaje):
        while True:
            try:
                return float(input(mensaje))
            except ValueError:
                self.mostrar_error("Ingrese un numero valido.")

    def mostrar_productos(self, productos):
        print("\nPRODUCTOS")
        print("-" * 68)
        print(f"{'Codigo':<10}{'Nombre':<28}{'Precio':>12}{'Stock':>10}")
        print("-" * 68)

        for producto in productos:
            print(
                f"{producto.codigo:<10}"
                f"{producto.nombre:<28}"
                f"${producto.precio:>11.2f}"
                f"{producto.stock:>10}"
            )

        if not productos:
            print("No hay productos para mostrar.")

        print("-" * 68)

    def mostrar_ventas(self, ventas):
        print("\nVENTAS")
        print("-" * 82)
        print(
            f"{'Numero':<10}{'Codigo':<10}{'Cantidad':<12}"
            f"{'Total':>12}{'Fecha':>18}{'Estado':>12}"
        )
        print("-" * 82)

        for venta in ventas:
            print(
                f"{venta.numero:<10}"
                f"{venta.codigo_producto:<10}"
                f"{venta.cantidad:<12}"
                f"${venta.total:>11.2f}"
                f"{venta.fecha:>18}"
                f"{venta.estado:>12}"
            )

        if not ventas:
            print("Aun no se realizan ventas.")

        print("-" * 82)

    def mostrar_reporte(self, reporte):
        print("\nREPORTE GENERAL")
        print("-" * 40)
        print(f"Productos registrados: {reporte['productos']}")
        print(f"Unidades en stock: {reporte['unidades_stock']}")
        print(f"Ventas activas: {reporte['ventas_activas']}")
        print(f"Ventas anuladas: {reporte['ventas_anuladas']}")
        print(f"Total vendido: ${reporte['total_vendido']:.2f}")
        print("Productos con stock menor a 5:")
        self.mostrar_productos(reporte["stock_bajo"])
        print("-" * 40)

    def mostrar_mensaje(self, mensaje):
        print(mensaje)

    def mostrar_error(self, mensaje):
        print(f"Error: {mensaje}")
