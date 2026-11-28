from datetime import date

ARCHIVO_PRODUCTOS = "productos.txt"
ARCHIVO_VENTAS = "ventas.txt"

class Producto:
    def __init__(self, codigo, nombre, precio, stock):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.stock = stock
class Venta:
    def __init__(self, numero, codigo_producto, cantidad, total, fecha, estado):
        self.numero = numero
        self.codigo_producto = codigo_producto
        self.cantidad = cantidad
        self.total = total
        self.fecha = fecha
        self.estado = estado
class Ferreteria:
    def __init__(self):
        self.productos = []
        self.ventas = []
        self.cargar()

    def registrar(self, nombre, precio, stock):
        nombre = nombre.strip()

        if not nombre or "," in nombre:
            raise ValueError("El nombre es obligatorio y no debe tener comas.")
        if precio <= 0:
            raise ValueError("El precio debe ser mayor que cero.")
        if not isinstance(stock, int) or isinstance(stock, bool) or stock < 0:
            raise ValueError("El stock debe ser un entero no negativo.")

        codigo = 1
        for producto in self.productos:
            if producto.codigo >= codigo:
                codigo = producto.codigo + 1

        producto = Producto(codigo, nombre, precio, stock)
        self.productos.append(producto)
        self.guardar()
        return producto

    def buscar_por_codigo(self, codigo):
        for producto in self.productos:
            if producto.codigo == codigo:
                return producto

        return None

    def buscar(self, nombre):
        nombre = nombre.strip().lower()
        return [
            producto for producto in self.productos
            if nombre in producto.nombre.lower()
        ]

    def vender(self, codigo, cantidad):
        if (
            not isinstance(cantidad, int)
            or isinstance(cantidad, bool)
            or cantidad <= 0
        ):
            raise ValueError("La cantidad debe ser un entero mayor que cero.")

        producto = self.buscar_por_codigo(codigo)
        if producto is None:
            raise ValueError(f"No existe el producto con codigo {codigo}.")
        if cantidad > producto.stock:
            raise ValueError(
                f"Solo hay {producto.stock} unidades disponibles."
            )

        total = producto.precio * cantidad
        if cantidad >= 10:
            total *= 0.90

        numero = 1
        for venta in self.ventas:
            if venta.numero >= numero:
                numero = venta.numero + 1

        venta = Venta(
            numero,
            codigo,
            cantidad,
            round(total, 2),
            str(date.today()),
            "Activa"
        )
        producto.stock -= cantidad
        self.ventas.append(venta)
        self.guardar()
        return venta

    def anular(self, numero):
        for venta in self.ventas:
            if venta.numero == numero:
                if venta.estado != "Activa":
                    raise ValueError("La venta ya esta anulada.")

                venta.estado = "Anulada"
                producto = self.buscar_por_codigo(venta.codigo_producto)
                if producto is not None:
                    producto.stock += venta.cantidad
                self.guardar()
                return venta

        raise ValueError(f"No existe la venta numero {numero}.")

    def reporte(self):
        ventas_activas = 0
        ventas_anuladas = 0
        total_vendido = 0

        for venta in self.ventas:
            if venta.estado == "Activa":
                ventas_activas += 1
                total_vendido += venta.total
            elif venta.estado == "Anulada":
                ventas_anuladas += 1

        stock_bajo = [
            producto for producto in self.productos
            if producto.stock < 5
        ]

        return {
            "productos": len(self.productos),
            "unidades_stock": sum(
                producto.stock for producto in self.productos
            ),
            "ventas_activas": ventas_activas,
            "ventas_anuladas": ventas_anuladas,
            "total_vendido": round(total_vendido, 2),
            "stock_bajo": stock_bajo
        }

    def guardar(self):
        with open(ARCHIVO_PRODUCTOS, "w", encoding="utf-8") as archivo:
            for producto in self.productos:
                archivo.write(
                    f"{producto.codigo},{producto.nombre},"
                    f"{producto.precio:.2f},{producto.stock}\n"
                )

        with open(ARCHIVO_VENTAS, "w", encoding="utf-8") as archivo:
            for venta in self.ventas:
                archivo.write(
                    f"{venta.numero},{venta.codigo_producto},"
                    f"{venta.cantidad},{venta.total:.2f},"
                    f"{venta.fecha},{venta.estado}\n"
                )

    def cargar(self):
        crear_archivos = False

        try:
            with open(ARCHIVO_PRODUCTOS, "r", encoding="utf-8") as archivo:
                for numero_linea, linea in enumerate(archivo, start=1):
                    if not linea.strip():
                        continue

                    datos = linea.strip().split(",")
                    if len(datos) != 4:
                        raise ValueError(
                            f"Registro invalido en {ARCHIVO_PRODUCTOS}, "
                            f"linea {numero_linea}."
                        )

                    codigo = int(datos[0])
                    nombre = datos[1].strip()
                    precio = float(datos[2])
                    stock = int(datos[3])

                    if codigo <= 0 or not nombre or precio <= 0 or stock < 0:
                        raise ValueError(
                            f"Registro invalido en {ARCHIVO_PRODUCTOS}, "
                            f"linea {numero_linea}."
                        )

                    self.productos.append(
                        Producto(codigo, nombre, precio, stock)
                    )

        except FileNotFoundError:
            self.productos = [
                Producto(1, "Martillo", 8.50, 20),
                Producto(2, "Caja de clavos", 2.25, 50),
                Producto(3, "Cinta métrica", 4.00, 15)
            ]
            crear_archivos = True

        try:
            with open(ARCHIVO_VENTAS, "r", encoding="utf-8") as archivo:
                for numero_linea, linea in enumerate(archivo, start=1):
                    if not linea.strip():
                        continue

                    datos = linea.strip().split(",")
                    if len(datos) != 6:
                        raise ValueError(
                            f"Registro invalido en {ARCHIVO_VENTAS}, "
                            f"linea {numero_linea}."
                        )

                    numero = int(datos[0])
                    codigo_producto = int(datos[1])
                    cantidad = int(datos[2])
                    total = float(datos[3])
                    fecha = datos[4].strip()
                    estado = datos[5].strip()

                    if (
                        numero <= 0
                        or codigo_producto <= 0
                        or cantidad <= 0
                        or total < 0
                        or not fecha
                        or estado not in ("Activa", "Anulada")
                    ):
                        raise ValueError(
                            f"Registro invalido en {ARCHIVO_VENTAS}, "
                            f"linea {numero_linea}."
                        )

                    self.ventas.append(
                        Venta(
                            numero,
                            codigo_producto,
                            cantidad,
                            total,
                            fecha,
                            estado
                        )
                    )
        except FileNotFoundError:
            crear_archivos = True
        if crear_archivos:
            self.guardar()
