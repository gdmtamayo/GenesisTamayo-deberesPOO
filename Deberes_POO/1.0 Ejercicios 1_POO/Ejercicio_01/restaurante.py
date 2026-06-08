class ItemMenu:
    def __init__(self, nombre, precio, categoria):
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria

    def mostrar_item(self):
        print(f"Plato: {self.nombre} | Categoría: {self.categoria} | Precio: ${self.precio}")

    def precio_dolares(self):
        print(f"El valor en el menú es de ${self.precio} USD.")

class PlatoEspecial(ItemMenu):
    def __init__(self, nombre, precio, categoria, ingrediente_extra):
        super().__init__(nombre, precio, categoria)
        self.ingrediente_extra = ingrediente_extra

    def cocinar(self):
        print(f"Cocinando {self.nombre} con un toque de {self.ingrediente_extra}.")

    def mostrar_extra(self):
        print(f"El ingrediente adicional es {self.ingrediente_extra}.")

# Interfaz
n = input("Nombre del plato: ")
p = float(input("Precio: "))
c = input("Categoría: ")
ex = input("Ingrediente extra: ")

plato = PlatoEspecial(n, p, c, ex)

print("\n1. Mostrar detalles e información de precio")
print("2. Cocinar plato y ver ingrediente extra")
opcion = int(input("Seleccione opción: "))

match opcion:
    case 1:
        plato.mostrar_item()
        plato.precio_dolares()
    case 2:
        plato.cocinar()
        plato.mostrar_extra()
    case _:
        print("Opción inválida")
        