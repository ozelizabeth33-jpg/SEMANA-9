from modelos.producto import Producto
from modelos.usuario import Usuario


class Restaurante:

    def __init__(self) -> None:

        # LISTAS
        self.productos: list[Producto] = []
        self.usuarios: list[Usuario] = []

        # TUPLA
        self.opciones_menu: tuple[str, ...] = (
            "Registrar producto",
            "Buscar producto",
            "Actualizar producto",
            "Eliminar producto",
            "Listar productos",
            "Registrar usuario",
            "Listar usuarios",
            "Mostrar categorías",
            "Salir"
        )

        # DICCIONARIO
        self.menu: dict[int, str] = {
            1: "Registrar producto",
            2: "Buscar producto",
            3: "Actualizar producto",
            4: "Eliminar producto",
            5: "Listar productos",
            6: "Registrar usuario",
            7: "Listar usuarios",
            8: "Mostrar categorías",
            9: "Salir"
        }

    # ---------------- PRODUCTOS ----------------

    def registrar_producto(self, producto: Producto) -> bool:

        for producto_existente in self.productos:
            if producto_existente.codigo == producto.codigo:
                return False

        self.productos.append(producto)
        return True

    def buscar_producto(self, codigo: str) -> Producto | None:

        for producto in self.productos:
            if producto.codigo == codigo:
                return producto

        return None

    def actualizar_producto(
        self,
        codigo: str,
        nombre: str,
        categoria: str,
        precio: float
    ) -> bool:

        producto = self.buscar_producto(codigo)

        if producto is None:
            return False

        producto.nombre = nombre
        producto.categoria = categoria
        producto.precio = precio

        return True

    def eliminar_producto(self, codigo: str) -> bool:

        producto = self.buscar_producto(codigo)

        if producto is None:
            return False

        self.productos.remove(producto)
        return True

    def listar_productos(self) -> list[Producto]:
        return self.productos.copy()

    # ---------------- USUARIOS ----------------

    def registrar_usuario(self, usuario: Usuario) -> bool:

        for usuario_existente in self.usuarios:
            if usuario_existente.identificacion == usuario.identificacion:
                return False

        self.usuarios.append(usuario)
        return True

    def listar_usuarios(self) -> list[Usuario]:
        return self.usuarios.copy()

    # ---------------- CATEGORÍAS ----------------

    def obtener_categorias(self) -> set[str]:

        categorias: set[str] = set()

        for producto in self.productos:
            categorias.add(producto.categoria)

        return categorias