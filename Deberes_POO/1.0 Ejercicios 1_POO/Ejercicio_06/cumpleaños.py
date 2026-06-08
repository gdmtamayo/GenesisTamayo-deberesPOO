class RegistroCumple:
    def __init__(self, persona, dia, mes):
        self.persona = persona
        self.dia = dia
        self.mes = mes

    def ver_registro(self):
        print(f"Cumpleaños de {self.persona} registrado el {self.dia}/{self.mes}.")

    def verificar_dia(self):
        print(f"Día a procesar: {self.dia}.")

class CalculadorCumple(RegistroCumple):
    def __init__(self, persona, dia, mes, ano_actual):
        super().__init__(persona, dia, mes)
        self.ano_actual = ano_actual

    def calcular_meses(self):
        print(f"Calculando meses para el evento en este año {self.ano_actual}.")

    def mostrar_ano_sistema(self):
        print(f"Año actual en el sistema: {self.ano_actual}.")

# Interfaz
pe = input("Nombre de la persona: ")
d = int(input("Día de nacimiento: "))
m = int(input("Mes (número): "))
a = int(input("Año actual: "))

cumple = CalculadorCumple(pe, d, m, a)

print("\n1. Ver registro de cumpleaños y verificar día")
print("2. Calcular meses restantes y ver año del sistema")
opcion = int(input("Seleccione opción: "))

match opcion:
    case 1:
        cumple.ver_registro()
        cumple.verificar_dia()
    case 2:
        cumple.calcular_meses()
        cumple.mostrar_ano_sistema()
    case _:
        print("Opción inválida")
        