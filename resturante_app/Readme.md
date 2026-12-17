Nombre: Darla Salome Iñiguez Brito 
## 1. Descripción del proyecto

El presente proyecto consiste en desarrollar un sistema básico de gestión de restaurante utilizando Programación Orientada a Objetos (POO) en Python.

El sistema permite registrar productos, como platos y bebidas, almacenar información de los clientes y administrar los datos mediante una clase principal llamada Restaurante.

El objetivo es aplicar los conceptos de clases, objetos, atributos, métodos, constructores e importaciones, organizando el programa en diferentes módulos.

## 2. Estructura del proyecto

El proyecto está organizado de la siguiente manera:

restaurante_app/
│
├── modelos/
│   ├── __init__.py
│   ├── producto.py
│   └── cliente.py
│
├── servicios/
│   ├── __init__.py
│   └── restaurante.py
│
└── main.py

README.md

### Descripción de los archivos

- producto.py: contiene la clase Producto, que almacena el nombre, categoría, precio y disponibilidad de los productos.
- cliente.py: contiene la clase Cliente, que almacena el nombre y teléfono de cada cliente.
- restaurante.py: contiene la clase Restaurante, encargada de registrar y administrar los productos y clientes.
- main.py: es el archivo principal desde donde se crean los objetos y se ejecutan los métodos del sistema.
- README.md: contiene la descripción, estructura y explicación del proyecto.

## 3. Funcionamiento del sistema

El programa permite:

- Crear un restaurante.
- Registrar diferentes productos.
- Registrar clientes.
- Agregar productos al restaurante.
- Almacenar los clientes registrados.
- Mostrar la información de los productos y clientes en la consola.

## 4. Conceptos de Programación Orientada a Objetos aplicados

En el desarrollo del proyecto se utilizaron clases y objetos para representar los elementos de un restaurante.

También se aplicaron constructores mediante el método `__init__()`, atributos para almacenar información, métodos para realizar operaciones y el método especial `__str__()` para representar los objetos como texto.

Además, se utilizaron importaciones para comunicar los diferentes módulos del proyecto.

## 5. Reflexión

La modularización del software es importante porque permite organizar el código de manera clara y ordenada. Separar las responsabilidades facilita comprender el funcionamiento de cada archivo, realizar modificaciones y corregir errores sin afectar todo el programa.

En este proyecto aprendí que trabajar con módulos permite desarrollar programas mejor organizados, reutilizables y fáciles de mantener.
