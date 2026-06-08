# ==============================================================================
# 1. ABSTRACCIÓN: Clase base 'Mascota' que define la estructura general de un animal doméstico.
# ==============================================================================
class Mascota:
    def __init__(self, nombre, edad, peso):  # AGREGADO 1: Atributo público 'peso'
        self.nombre = nombre
        self.peso = peso                      
        self.__edad = edad                    # 2. ENCAPSULAMIENTO: Atributo privado.

    # AGREGADO 2: Nuevo método para mostrar datos generales y protegidos
    def mostrar_ficha(self):
        print(f"Mascota: {self.nombre} | Peso: {self.peso}kg | Edad: {self.__edad} años")

    def hacer_sonido(self):
        pass

# ==============================================================================
# 3. HERENCIA: 'Perro' hereda de 'Mascota'
# ==============================================================================
class Perro(Mascota):
    def hacer_sonido(self):  # 4. POLIMORFISMO: Comportamiento específico para Perro
        print(f"{self.nombre} dice: ¡Guau! ¡Guau!")

# ==============================================================================
# 3. HERENCIA: 'Gato' hereda de 'Mascota'
# ==============================================================================
class Gato(Mascota):
    def hacer_sonido(self):  # 4. POLIMORFISMO: Comportamiento específico para Gato
        print(f"{self.nombre} dice: ¡Miau! ¡Miau!")

# --- Prueba ---
if __name__ == "__main__":
    animales = [Perro("Max", 3, 15), Gato("Luna", 2, 4)]
    for a in animales:
        a.mostrar_ficha()     # Llama al nuevo método
        a.hacer_sonido()      # Polimorfismo
        print()
        
        