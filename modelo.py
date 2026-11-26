class Producto:
    def __init__(self, codigo, nombre, precio, stock):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.stock = stock


class Ferreteria:
    def __init__(self):
        self.productos = [
            Producto(1, "Martillo", 8.50, 20),
            Producto(2, "Caja de clavos", 2.25, 50),
            Producto(3, "Cinta metrica", 4.00, 15),
        ]

    def registrar(self, nombre, precio, stock):
        nombre = nombre.strip()
        if not nombre or "," in nombre:
            raise ValueError("El nombre es obligatorio y no debe tener comas.")
        if precio <= 0:
            raise ValueError("El precio debe ser mayor que cero.")
        if stock < 0:
            raise ValueError("El stock no puede ser negativo.")

        codigo = len(self.productos) + 1
        producto = Producto(codigo, nombre, precio, stock)
        self.productos.append(producto)
        return producto
