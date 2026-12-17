
class Producto:
    
    def __init__(self, nombre, categoria, precio, disponible=True):
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio
        self.disponible = disponible

    def cambiar_disponibilidad(self, estado):
        self.disponible = estado

    def __str__(self):
        estado = "Disponible" if self.disponible else "No disponible"

        return (
            f"Producto: {self.nombre} | "
            f"Categoría: {self.categoria} | "
            f"Precio: ${self.precio:.2f} | "
            f"Estado: {estado}"
        )
