class PerroAlumno:
    def __init__(self, nombre, edad_meses, dueno):
        self.nombre = nombre
        self.edad_meses = edad_meses
        self.dueno = dueno

    def fichar_cachorro(self):
        print(f"Perrito: {self.nombre} | Edad: {self.edad_meses} meses | Dueño: {self.dueno}.")

    def ver_propietario(self):
        print(f"Representante a contactar: {self.dueno}.")

class PerroEspecialidad(PerroAlumno):
    def __init__(self, nombre, edad_meses, dueno, truco):
        super().__init__(nombre, edad_meses, dueno)
        self.truco = truco

    def entrenar_truco(self):
        print(f"{self.nombre} está practicando el ejercicio: {self.truco}.")

    def mostrar_truco(self):
        print(f"Truco principal aprendido: {self.truco}.")

# Interfaz
np = input("Nombre del cachorro: ")
ed = int(input("Edad en meses: "))
du = input("Nombre del dueño: ")
tr = input("Truco asignado: ")

perrito = PerroEspecialidad(np, ed, du, tr)

print("\n1. Registrar cachorro y ver información del dueño")
print("2. Enviar a entrenamiento y mostrar truco")
opcion = int(input("Seleccione opción: "))

match opcion:
    case 1:
        perrito.fichar_cachorro()
        perrito.ver_propietario()
    case 2:
        perrito.entrenar_truco()
        perrito.mostrar_truco()
    case _:
        print("Opción inválida")
        