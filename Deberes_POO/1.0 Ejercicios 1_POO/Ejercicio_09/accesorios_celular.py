class Accesorio:
    def __init__(self, item, precio, marca_celular):
        self.item = item
        self.precio = precio
        self.marca_celular = marca_celular

    def describir_accesorio(self):
        print(f"Artículo: {self.item} | Compatible con: {self.marca_celular} | Precio: ${self.precio}.")

    def mostrar_precio(self):
        print(f"Costo al público: ${self.precio}.")

class AccesorioTecnologico(Accesorio):
    def __init__(self, item, precio, marca_celular, color):
        super().__init__(item, precio, marca_celular)
        self.color = color

    def vender_item(self):
        print(f"Facturando {self.item} para teléfono {self.marca_celular}.")

    def mostrar_color(self):
        print(f"Variante de color elegida: {self.color}.")

# Interfaz
it = input("Nombre del accesorio: ")
pr = float(input("Precio: "))
mc = input("Marca de celular compatible: ")
cl = input("Color: ")

acc = AccesorioTecnologico(it, pr, mc, cl)

print("\n1. Describir accesorio y consultar precio en caja")
print("2. Procesar venta del artículo y verificar color")
opcion = int(input("Seleccione opción: "))

match opcion:
    case 1:
        acc.describir_accesorio()
        acc.mostrar_precio()
    case 2:
        acc.vender_item()
        acc.mostrar_color()
    case _:
        print("Opción inválida")
        