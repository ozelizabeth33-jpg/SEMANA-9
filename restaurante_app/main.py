from modelos.producto import Producto
from modelos.usuario import Usuario
from servicios.restaurante import Restaurante


def mostrar_menu(restaurante: Restaurante) -> None:

    print("\n" + "=" * 45)
    print("        SISTEMA DE RESTAURANTE")
    print("=" * 45)

    for numero, opcion in restaurante.menu.items():
        print(f"{numero}. {opcion}")

    print("=" * 45)


def registrar_producto(restaurante: Restaurante) -> None:

    print("\n--- REGISTRAR PRODUCTO ---")

    codigo = input("Código: ").strip()
    nombre = input("Nombre: ").strip()
    categoria = input("Categoría: ").strip()

    try:
        precio = float(input("Precio: "))

        if precio < 0:
            print("El precio no puede ser negativo.")
            return

    except ValueError:
        print("Debe ingresar un precio válido.")
        return

    if codigo == "" or nombre == "" or categoria == "":
        print("Todos los campos son obligatorios.")
        return

    producto = Producto(
        codigo,
        nombre,
        categoria,
        precio
    )

    if restaurante.registrar_producto(producto):
        print("Producto registrado correctamente.")
    else:
        print("ERROR: ese código ya existe.")


def buscar_producto(restaurante: Restaurante) -> None:

    print("\n--- BUSCAR PRODUCTO ---")

    codigo = input("Ingrese el código: ").strip()

    producto = restaurante.buscar_producto(codigo)

    if producto is None:
        print("Producto no encontrado.")
    else:
        print("\nProducto encontrado:")
        print(producto)


def actualizar_producto(restaurante: Restaurante) -> None:

    print("\n--- ACTUALIZAR PRODUCTO ---")

    codigo = input("Código del producto: ").strip()

    producto = restaurante.buscar_producto(codigo)

    if producto is None:
        print("Producto no encontrado.")
        return

    nombre = input("Nuevo nombre: ").strip()
    categoria = input("Nueva categoría: ").strip()

    try:
        precio = float(input("Nuevo precio: "))

        if precio < 0:
            print("El precio no puede ser negativo.")
            return

    except ValueError:
        print("Precio inválido.")
        return

    restaurante.actualizar_producto(
        codigo,
        nombre,
        categoria,
        precio
    )

    print("Producto actualizado correctamente.")


def eliminar_producto(restaurante: Restaurante) -> None:

    print("\n--- ELIMINAR PRODUCTO ---")

    codigo = input("Código del producto: ").strip()

    if restaurante.eliminar_producto(codigo):
        print("Producto eliminado correctamente.")
    else:
        print("Producto no encontrado.")


def listar_productos(restaurante: Restaurante) -> None:

    print("\n--- LISTA DE PRODUCTOS ---")

    productos = restaurante.listar_productos()

    if len(productos) == 0:
        print("No existen productos registrados.")
        return

    for producto in productos:
        print(producto)


def registrar_usuario(restaurante: Restaurante) -> None:

    print("\n--- REGISTRAR USUARIO ---")

    identificacion = input("Identificación: ").strip()
    nombre = input("Nombre: ").strip()
    correo = input("Correo: ").strip()

    if identificacion == "" or nombre == "" or correo == "":
        print("Todos los campos son obligatorios.")
        return

    usuario = Usuario(
        identificacion,
        nombre,
        correo
    )

    if restaurante.registrar_usuario(usuario):
        print("Usuario registrado correctamente.")
    else:
        print("ERROR: esa identificación ya existe.")


def listar_usuarios(restaurante: Restaurante) -> None:

    print("\n--- LISTA DE USUARIOS ---")

    usuarios = restaurante.listar_usuarios()

    if len(usuarios) == 0:
        print("No existen usuarios registrados.")
        return

    for usuario in usuarios:
        print(usuario)


def mostrar_categorias(restaurante: Restaurante) -> None:

    print("\n--- CATEGORÍAS ÚNICAS ---")

    categorias = restaurante.obtener_categorias()

    if len(categorias) == 0:
        print("No existen categorías registradas.")
        return

    for categoria in sorted(categorias):
        print(f"- {categoria}")


def main() -> None:

    restaurante = Restaurante()

    while True:

        mostrar_menu(restaurante)

        try:
            opcion = int(input("Seleccione una opción: "))

        except ValueError:
            print("Debe ingresar un número.")
            continue

        if opcion == 1:
            registrar_producto(restaurante)

        elif opcion == 2:
            buscar_producto(restaurante)

        elif opcion == 3:
            actualizar_producto(restaurante)

        elif opcion == 4:
            eliminar_producto(restaurante)

        elif opcion == 5:
            listar_productos(restaurante)

        elif opcion == 6:
            registrar_usuario(restaurante)

        elif opcion == 7:
            listar_usuarios(restaurante)

        elif opcion == 8:
            mostrar_categorias(restaurante)

        elif opcion == 9:
            print("\nPrograma finalizado.")
            break

        else:
            print("Opción no válida.")


if __name__ == "__main__":
    main()