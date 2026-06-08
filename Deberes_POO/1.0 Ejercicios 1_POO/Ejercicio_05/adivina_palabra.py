class JuegoPalabra:
    def __init__(self, palabra_secreta, pista, intentos):
        self.palabra_secreta = palabra_secreta
        self.pista = pista
        self.intentos = intentos

    def dar_pista(self):
        print(f"Pista del juego: {self.pista}.")

    def mostrar_intentos(self):
        print(f"Oportunidades restantes: {self.intentos}.")

class JuegoAvanzado(JuegoPalabra):
    def __init__(self, palabra_secreta, pista, intentos, dificultad):
        super().__init__(palabra_secreta, pista, intentos)
        self.dificultad = dificultad

    def iniciar(self):
        print(f"Partida iniciada en el nivel {self.dificultad}.")

    def mostrar_dificultad(self):
        print(f"Dificultad de la sesión: {self.dificultad}.")

# Interfaz
ps = input("Palabra secreta: ")
pi = input("Pista: ")
it = int(input("Número de intentos: "))
df = input("Dificultad: ")

juego = JuegoAvanzado(ps, pi, it, df)

print("\n1. Ver pista y consultar intentos")
print("2. Iniciar el juego y ver dificultad")
opcion = int(input("Seleccione opción: "))

match opcion:
    case 1:
        juego.dar_pista()
        juego.mostrar_intentos()
    case 2:
        juego.iniciar()
        juego.mostrar_dificultad()
    case _:
        print("Opción inválida")
        