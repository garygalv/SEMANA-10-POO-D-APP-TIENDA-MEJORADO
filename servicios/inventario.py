from modelos.id_productos import Producto

class Inventario:
    """
    Clase que gestiona el inventario de productos.
    - Usa una lista para almacenar objetos Producto (simple y eficiente para esta escala).
    - Métodos para CRUD: añadir (valida ID único), eliminar, actualizar, buscar (parcial), listar.
    - Decisión de diseño: Búsqueda parcial insensible a mayúsculas para usabilidad.
    """
    def __init__(self):
        self._productos = []  # Lista de objetos Producto

    def anadir_producto(self, id_producto: str, nombre: str, cantidad: int, precio: float) -> str:
        # Validar ID único
        if any(p.id_producto == id_producto for p in self._productos):
            return f"Error: Ya existe un producto con ID {id_producto}"
        try:
            nuevo_producto = Producto(id_producto, nombre, cantidad, precio)
            self._productos.append(nuevo_producto)
            return f"Producto añadido: {nuevo_producto}"
        except ValueError as e:
            return f"Error al añadir: {e}"

    def eliminar_producto(self, id_producto: str) -> str:
        for i, producto in enumerate(self._productos):
            if producto.id_producto == id_producto:
                del self._productos[i]
                return f"Producto con ID {id_producto} eliminado correctamente"
        return f"Error: No existe producto con ID {id_producto}"

    def actualizar_producto(self, id_producto: str, nueva_cantidad: int = None, nuevo_precio: float = None) -> str:
        for producto in self._productos:
            if producto.id_producto == id_producto:
                if nueva_cantidad is not None:
                    producto.cantidad = nueva_cantidad
                if nuevo_precio is not None:
                    producto.precio = nuevo_precio
                return f"Producto actualizado: {producto}"
        return f"Error: No existe producto con ID {id_producto}"

    def buscar_por_nombre(self, texto: str):
        texto = texto.lower().strip()
        resultados = [p for p in self._productos if texto in p.nombre.lower()]
        if resultados:
            return resultados
        return None

    def listar_todos(self):
        return self._productos if self._productos else None