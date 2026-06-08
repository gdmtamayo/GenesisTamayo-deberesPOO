class Computadora:
    def __init__(self, marca, procesador, ram):
        self.marca = marca
        self.procesador = procesador
        self.ram = ram

    def encender_pc(self):
        print(f"Iniciando {self.marca} | CPU: {self.procesador} | RAM: {self.ram}GB.")

    def verificar_hardware(self):
        print(f"Hardware listo: CPU {self.procesador} y RAM de {self.ram}GB.")

class LaptopGaming(Computadora):
    def __init__(self, marca, procesador, ram, tarjeta_grafica):
        super().__init__(marca, procesador, ram)
        self.tarjeta_grafica = tarjeta_grafica

    def ejecutar_juego(self):
        print(f"Corriendo videojuego de alta exigencia con la tarjeta {self.tarjeta_grafica}.")

    def mostrar_grafica(self):
        print(f"Componente gráfico: GPU dedicada {self.tarjeta_grafica}.")

# Interfaz
mr = input("Marca del equipo: ")
pc = input("Procesador: ")
rm = int(input("Gigas de RAM: "))
tg = input("Tarjeta de video: ")

laptop = LaptopGaming(mr, pc, rm, tg)

print("\n1. Encender computadora y verificar componentes")
print("2. Lanzar prueba de juego y revisar tarjeta gráfica")
opcion = int(input("Seleccione opción: "))

match opcion:
    case 1:
        laptop.encender_pc()
        laptop.verificar_hardware()
    case 2:
        laptop.ejecutar_juego()
        laptop.mostrar_grafica()
    case _:
        print("Opción inválida")
        