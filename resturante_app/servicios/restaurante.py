class Restaurante:

    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        self.productos.append(producto)

    def registrar_cliente(self, cliente):
        self.clientes.append(cliente)

    def mostrar_productos(self):
        print("\nPRODUCTOS DEL RESTAURANTE")

        if not self.productos:
            print("No hay productos registrados.")
            return

        for producto in self.productos:
            print(producto)

    def mostrar_clientes(self):
        print("\nCLIENTES REGISTRADOS")

        if not self.clientes:
            print("No hay clientes registrados.")
            return

        for cliente in self.clientes:
            print(cliente)

    def __str__(self):
        return (
            f"Restaurante: {self.nombre} | "
            f"Productos: {len(self.productos)} | "
            f"Clientes: {len(self.clientes)}"
        )
