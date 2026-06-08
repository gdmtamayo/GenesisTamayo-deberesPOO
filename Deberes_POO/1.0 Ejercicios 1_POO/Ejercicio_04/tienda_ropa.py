class Prenda:
    def __init__(self, tipo, precio, color):
        self.tipo = tipo
        self.precio = precio
        self.color = color

    def mostrar_prenda(self):
        print(f"Artículo: {self.tipo} | Color: {self.color} | Precio: ${self.precio}.")

    def liquidar(self):
        print(f"El artículo {self.tipo} entra inmediatamente en promoción.")

class PrendaMarca(Prenda):
    def __init__(self, tipo, precio, color, marca):
        super().__init__(tipo, precio, color)
        self.marca = marca

    def exhibir(self):
        print(f"Exhibiendo {self.tipo} {self.marca} en el mostrador.")

    def mostrar_marca(self):
        print(f"Marca oficial de diseño: {self.marca}.")

# Interfaz
t = input("Tipo de prenda: ")
pr = float(input("Precio: "))
co = input("Color: ")
ma = input("Marca: ")

ropa = PrendaMarca(t, pr, co, ma)

print("\n1. Mostrar prenda y aplicar liquidación")
print("2. Exhibir en tienda y ver marca del producto")
opcion = int(input("Seleccione opción: "))

match opcion:
    case 1:
        ropa.mostrar_prenda()
        ropa.liquidar()
    case 2:
        ropa.exhibir()
        ropa.mostrar_marca()
    case _:
        print("Opción inválida")
        
        