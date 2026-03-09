class Producto:
    """
    Clase que representa un producto en el inventario.
    - Atributos encapsulados con _ (protected) para promover el uso de getters/setters.
    - Constructor inicializa todos los atributos.
    - Decisión de diseño: ID como string para flexibilidad (ej: códigos alfanuméricos).
    """
    def __init__(self, id_producto: str, nombre: str, cantidad: int, precio: float):
        self._id_producto = id_producto.strip()
        self._nombre = nombre.strip()
        self._cantidad = cantidad
        self._precio = precio

    # Getters
    @property
    def id_producto(self):
        return self._id_producto

    @property
    def nombre(self):
        return self._nombre

    @property
    def cantidad(self):
        return self._cantidad

    @property
    def precio(self):
        return self._precio

    # Setters con validaciones básicas
    @id_producto.setter
    def id_producto(self, nuevo_id: str):
        if not nuevo_id.strip():
            raise ValueError("ID no puede estar vacío")
        self._id_producto = nuevo_id.strip()

    @nombre.setter
    def nombre(self, nuevo_nombre: str):
        if not nuevo_nombre.strip():
            raise ValueError("Nombre no puede estar vacío")
        self._nombre = nuevo_nombre.strip()

    @cantidad.setter
    def cantidad(self, nueva_cantidad: int):
        if nueva_cantidad < 0:
            raise ValueError("Cantidad no puede ser negativa")
        self._cantidad = nueva_cantidad

    @precio.setter
    def precio(self, nuevo_precio: float):
        if nuevo_precio < 0:
            raise ValueError("Precio no puede ser negativo")
        self._precio = nuevo_precio

    def __str__(self):
        return f"ID: {self._id_producto} | Nombre: {self._nombre} | Cantidad: {self._cantidad} | Precio: ${self._precio:.2f}"