# restaurante_app - Semana 9

## Nombre del estudiante

ELIZABETH GUIZ

## Descripción

El proyecto **restaurante_app** es un sistema desarrollado en Python para administrar productos y usuarios de un restaurante mediante programación orientada a objetos.

En esta Semana 9 se incorporan estructuras de datos de Python para organizar y administrar la información del sistema.

## Estructura del proyecto

```text
restaurante_app/
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── usuario.py
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
├── main.py
└── README.md
```

## Componentes principales

### Producto

La clase `Producto` representa un producto del restaurante y contiene:

* Código
* Nombre
* Categoría
* Precio

### Usuario

La clase `Usuario` representa una persona registrada en el sistema y contiene:

* Identificación
* Nombre
* Correo

### Restaurante

La clase `Restaurante` administra las colecciones de productos y usuarios y contiene las operaciones principales del sistema.

### main.py

Es el punto de entrada del programa. Presenta el menú interactivo, solicita los datos mediante `input()` y utiliza los métodos de la clase `Restaurante`.

## Estructuras de datos utilizadas

### Lista

Se utilizan listas para almacenar los productos y usuarios registrados.

```python
self.productos = []
self.usuarios = []
```

Las listas permiten administrar colecciones dinámicas de objetos.

### Tupla

Se utiliza una tupla para almacenar las opciones estables del menú:

```python
self.opciones_menu = (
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
```

### Diccionario

Se utiliza un diccionario para relacionar el número de cada opción con su descripción:

```python
self.menu = {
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
```

### Conjunto

Se utiliza un conjunto para obtener las categorías de los productos sin repetirlas.

```python
categorias = set()
```

Esto permite mostrar únicamente las categorías únicas registradas.

## Funcionalidades

El sistema permite:

1. Registrar productos.
2. Buscar productos mediante su código.
3. Actualizar productos.
4. Eliminar productos.
5. Listar productos.
6. Registrar usuarios.
7. Listar usuarios.
8. Mostrar categorías sin duplicados.
9. Salir del programa.

También se realizan validaciones para evitar códigos de productos e identificaciones de usuarios duplicados.

## Ejecución

Para ejecutar el programa se debe abrir una terminal dentro de la carpeta del proyecto y utilizar:

```bash
python main.py
```

## Reflexión

Las estructuras de datos permiten organizar la información de acuerdo con las necesidades del sistema. Las listas son útiles para colecciones dinámicas, las tuplas permiten conservar información estable, los diccionarios relacionan claves con valores y los conjuntos permiten trabajar con información sin duplicados.

Seleccionar correctamente una estructura de datos ayuda a desarrollar programas más organizados, claros y funcionales.
