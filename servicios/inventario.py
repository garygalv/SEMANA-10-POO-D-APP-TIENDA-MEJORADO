from modelos.id_productos import Producto
import os

class Inventario:
    """
    Gestión del inventario con persistencia en archivo 'inventario.txt'.
    - Carga automática al iniciar
    - Guarda cambios inmediatamente después de cada operación (añadir, actualizar, eliminar)
    - Manejo de excepciones para operaciones de archivo
    """
    ARCHIVO = "inventario.txt"

    def __init__(self):
        self._productos = []
        self._cargar_desde_archivo()

    def _cargar_desde_archivo(self):
        """Carga los productos desde el archivo al iniciar"""
        if not os.path.exists(self.ARCHIVO):
            print(f"Archivo {self.ARCHIVO} no encontrado → se creará uno nuevo al guardar.")
            return

        try:
            with open(self.ARCHIVO, 'r', encoding='utf-8') as f:
                for linea in f:
                    if linea.strip():  # ignora líneas vacías
                        producto = Producto.from_line(linea)
                        self._productos.append(producto)
            print(f"Inventario cargado correctamente: {len(self._productos)} productos.")
        except FileNotFoundError:
            print(f"Archivo {self.ARCHIVO} no encontrado → inventario inicia vacío.")
        except PermissionError:
            print(f"Error de permisos: no se puede leer {self.ARCHIVO}. Verifica permisos.")
        except ValueError as e:
            print(f"Error en formato del archivo: {e}. Algunas líneas ignoradas.")
        except Exception as e:
            print(f"Error inesperado al cargar archivo: {e}")

    def _guardar_en_archivo(self):
        """Guarda todos los productos en el archivo (sobrescribe)"""
        try:
            with open(self.ARCHIVO, 'w', encoding='utf-8') as f:
                for producto in self._productos:
                    f.write(producto.to_line())
            return True
        except PermissionError:
            print(f"Error: No tienes permisos para escribir en {self.ARCHIVO}")
            return False
        except Exception as e:
            print(f"Error al guardar archivo: {e}")
            return False

    def anadir_producto(self, id_producto: str, nombre: str, cantidad: int, precio: float) -> str:
        if any(p.id_producto == id_producto for p in self._productos):
            return f"Error: Ya existe un producto con ID {id_producto}"

        try:
            nuevo = Producto(id_producto, nombre, cantidad, precio)
            self._productos.append(nuevo)
            if self._guardar_en_archivo():
                return f"Producto añadido y guardado: {nuevo}"
            else:
                self._productos.pop()  # deshacer si falló el guardado
                return "Producto añadido temporalmente, pero fallo al guardar en archivo"
        except ValueError as e:
            return f"Error de validación: {e}"

    def eliminar_producto(self, id_producto: str) -> str:
        for i, p in enumerate(self._productos):
            if p.id_producto == id_producto:
                eliminado = self._productos.pop(i)
                if self._guardar_en_archivo():
                    return f"Producto eliminado y guardado: {eliminado}"
                else:
                    self._productos.insert(i, eliminado)  # rollback
                    return "Eliminación temporal, pero fallo al guardar"
        return f"No se encontró producto con ID {id_producto}"

    def actualizar_producto(self, id_producto: str, nueva_cantidad: int = None, nuevo_precio: float = None) -> str:
        for p in self._productos:
            if p.id_producto == id_producto:
                try:
                    original_cant = p.cantidad
                    original_prec = p.precio

                    if nueva_cantidad is not None:
                        p.cantidad = nueva_cantidad
                    if nuevo_precio is not None:
                        p.precio = nuevo_precio

                    if self._guardar_en_archivo():
                        return f"Producto actualizado y guardado: {p}"
                    else:
                        # rollback
                        p.cantidad = original_cant
                        p.precio = original_prec
                        return "Actualización temporal, pero fallo al guardar"
                except ValueError as e:
                    return f"Error al actualizar: {e}"
        return f"No se encontró producto con ID {id_producto}"

    def buscar_por_nombre(self, texto: str):
        texto = texto.lower().strip()
        return [p for p in self._productos if texto in p.nombre.lower()]

    def listar_todos(self):
        return self._productos if self._productos else None