from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def main():

    restaurante = Restaurante("Darla Restaurant")

    producto1 = Producto(
        "Arroz relleno",
        "Plato principal",
        3.50
    )

    producto2 = Producto(
        "Jugo de papaya",
        "Bebida",
        1.25
    )

    producto3 = Producto(
        "Patacones",
        "Acompañamiento",
        2.00
    )

    restaurante.agregar_producto(producto1)
    restaurante.agregar_producto(producto2)
    restaurante.agregar_producto(producto3)

    cliente1 = Cliente("María López", "0991234567")
    cliente2 = Cliente("Carlos Pérez", "0987654321")

    restaurante.registrar_cliente(cliente1)
    restaurante.registrar_cliente(cliente2)

    print("=" * 45)
    print(restaurante)

    restaurante.mostrar_productos()
    restaurante.mostrar_clientes()

    print("\nProceso finalizado correctamente.")

if __name__ == "__main__":
    main()
