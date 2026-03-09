from servicios.inventario import Inventario

def mostrar_menu():
    print("\n" + "═" * 50)
    print("     SISTEMA DE GESTIÓN DE INVENTARIOS - Tienda")
    print("═" * 50)
    print("1. Añadir producto")
    print("2. Eliminar producto")
    print("3. Actualizar producto")
    print("4. Buscar producto por nombre")
    print("5. Listar todos los productos")
    print("0. Salir")
    print("═" * 50)

def main():
    inventario = Inventario()

    while True:
        mostrar_menu()
        opcion = input("Elige una opción: ").strip()

        if opcion == "0":
            print("\n¡Gracias por usar el sistema! 👋")
            break

        elif opcion == "1":
            id_prod = input("ID único: ").strip()
            nombre = input("Nombre: ").strip()
            while True:
                try:
                    cantidad = int(input("Cantidad: ").strip())
                    precio = float(input("Precio: ").strip())
                    break
                except ValueError:
                    print("⚠️ Ingresa números válidos para cantidad y precio.")
            print(inventario.anadir_producto(id_prod, nombre, cantidad, precio))

        elif opcion == "2":
            id_prod = input("ID del producto a eliminar: ").strip()
            print(inventario.eliminar_producto(id_prod))

        elif opcion == "3":
            id_prod = input("ID del producto a actualizar: ").strip()
            nueva_cant = input("Nueva cantidad (deja vacío si no cambias): ").strip()
            nueva_cant = int(nueva_cant) if nueva_cant else None
            nuevo_prec = input("Nuevo precio (deja vacío si no cambias): ").strip()
            nuevo_prec = float(nuevo_prec) if nuevo_prec else None
            print(inventario.actualizar_producto(id_prod, nueva_cant, nuevo_prec))

        elif opcion == "4":
            texto = input("Texto a buscar en nombre: ").strip()
            resultados = inventario.buscar_por_nombre(texto)
            if resultados:
                print("\nResultados:")
                for prod in resultados:
                    print(f"  - {prod}")
            else:
                print("No se encontraron productos.")

        elif opcion == "5":
            todos = inventario.listar_todos()
            if todos:
                print("\nInventario actual:")
                for prod in todos:
                    print(f"  - {prod}")
            else:
                print("El inventario está vacío.")

        else:
            print("Opción inválida. Intenta nuevamente.")

if __name__ == "__main__":
    main()