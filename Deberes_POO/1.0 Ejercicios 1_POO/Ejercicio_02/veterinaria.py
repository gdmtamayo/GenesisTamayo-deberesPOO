class Mascota:
    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def info_mascota(self):
        print(f"Mascota: {self.nombre} | Especie: {self.especie} | Edad: {self.edad} años.")

    def cumplir_ano(self):
        self.edad += 1
        print(f"¡{self.nombre} ahora tiene {self.edad} años!")

class PacientePerro(Mascota):
    def __init__(self, nombre, especie, edad, raza):
        super().__init__(nombre, especie, edad)
        self.raza = raza

    def atender(self):
        print(f"Atendiendo en consulta médica al {self.especie} {self.nombre}.")

    def ver_raza(self):
        print(f"La raza confirmada es {self.raza}.")

# Interfaz
n = input("Nombre de la mascota: ")
es = input("Especie: ")
ed = int(input("Edad: "))
rz = input("Raza: ")

perro = PacientePerro(n, es, ed, rz)

print("\n1. Ver información general y cumplir año")
print("2. Atender paciente y verificar raza")
opcion = int(input("Seleccione opción: "))

match opcion:
    case 1:
        perro.info_mascota()
        perro.cumplir_ano()
    case 2:
        perro.atender()
        perro.ver_raza()
    case _:
        print("Opción inválida")
        
        