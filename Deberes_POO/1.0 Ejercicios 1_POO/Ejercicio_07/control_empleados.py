class Empleado:
    def __init__(self, nombre, cargo, sueldo):
        self.nombre = nombre
        self.cargo = cargo
        self.sueldo = sueldo

    def presentarse(self):
        print(f"Empleado: {self.nombre} | Cargo: {self.cargo}.")

    def ver_sueldo_base(self):
        print(f"Sueldo base asignado: ${self.sueldo}.")

class EmpleadoCorporativo(Empleado):
    def __init__(self, nombre, cargo, sueldo, departamento):
        super().__init__(nombre, cargo, sueldo)
        self.departamento = departamento

    def trabajar(self):
        print(f"{self.nombre} inició actividades en {self.departamento}.")

    def mostrar_departamento(self):
        print(f"Asignado al área de: {self.departamento}.")

# Interfaz
nom = input("Nombre del empleado: ")
car = input("Cargo: ")
su = float(input("Sueldo: "))
dp = input("Departamento: ")

emp = EmpleadoCorporativo(nom, car, su, dp)

print("\n1. Presentar empleado y revisar sueldo base")
print("2. Registrar inicio de labor y ver departamento")
opcion = int(input("Seleccione opción: "))

match opcion:
    case 1:
        emp.presentarse()
        emp.ver_sueldo_base()
    case 2:
        emp.trabajar()
        emp.mostrar_departamento()
    case _:
        print("Opción inválida")
        
        