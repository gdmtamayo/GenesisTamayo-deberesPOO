class Pasaje:
    def __init__(self, vuelo, pasajero, destino):
        self.vuelo = vuelo
        self.pasajero = pasajero
        self.destino = destino

    def mostrar_ticket(self):
        print(f"Pasajero: {self.pasajero} | Vuelo: {self.vuelo} | Destino: {self.destino}.")

    def chequear_destino(self):
        print(f"Destino validado hacia: {self.destino}.")

class PasajeVIP(Pasaje):
    def __init__(self, vuelo, pasajero, destino, asiento):
        super().__init__(vuelo, pasajero, destino)
        self.asiento = asiento

    def abordar(self):
        print(f"El pasajero VIP {self.pasajero} está abordando el avión.")

    def mostrar_asiento(self):
        print(f"Asiento asignado en primera clase: {self.asiento}.")

# Interfaz
v = input("Código de vuelo: ")
pa = input("Nombre del pasajero: ")
de = input("Destino: ")
asnt = input("Asiento VIP: ")

vuelo = PasajeVIP(v, pa, de, asnt)

print("\n1. Ver ticket de abordaje y chequear destino")
print("2. Iniciar proceso de abordaje y ver asiento")
opcion = int(input("Seleccione opción: "))

match opcion:
    case 1:
        vuelo.mostrar_ticket()
        vuelo.chequear_destino()
    case 2:
        vuelo.abordar()
        vuelo.mostrar_asiento()
    case _:
        print("Opción inválida")
        
        