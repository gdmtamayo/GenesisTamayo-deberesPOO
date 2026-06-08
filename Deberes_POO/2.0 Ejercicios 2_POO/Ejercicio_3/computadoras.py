# ==============================================================================
# 1. ABSTRACCIÓN: Definimos la clase base 'Computadora' que actúa como un molde 
# general para cualquier tipo de computadora, omitiendo detalles complejos.
# ==============================================================================
class Computadora:
    def __init__(self, marca, modelo, ram):
        self.marca = marca          # Atributo público: Marca del equipo
        self.modelo = modelo        # AGREGADO 1: Atributo público para el modelo
        self.ram = ram              # Atributo público: Cantidad de memoria RAM
        
        # 2. ENCAPSULAMIENTO: El atributo '__encendida' es privado (usa doble guión bajo).
        # Esto impide que se modifique su estado directamente desde fuera de la clase.
        self.__encendida = False  

    # Método público para interactuar de forma segura con el atributo privado
    def arrancar(self):
        self.__encendida = True
        print(f"{self.marca} {self.modelo} encendida con éxito.")

    # AGREGADO 2: Nuevo método general para mostrar la configuración técnica
    def mostrar_especificaciones(self):
        print(f"Especificaciones -> Memoria RAM instalada: {self.ram}GB")

    # Método abstracto general que será redefinido por las subclases
    def trabajar(self):
        pass


# ==============================================================================
# 3. HERENCIA: La clase 'Laptop' hereda todas las propiedades de 'Computadora'
# ==============================================================================
class Laptop(Computadora):
    # 4. POLIMORFISMO: Redefinimos el método 'trabajar' adaptado para una Laptop
    def trabajar(self):  
        print(f"Laptop {self.marca} procesando tareas en movilidad (uso de batería).")


# ==============================================================================
# 3. HERENCIA: La clase 'Servidor' también hereda de la clase base 'Computadora'
# ==============================================================================
class Servidor(Computadora):
    # 4. POLIMORFISMO: El mismo método 'trabajar' se comporta diferente en un Servidor
    def trabajar(self):  
        print(f"Servidor {self.marca} respondiendo peticiones web en la nube (24/7).")


# ==============================================================================
# --- PRUEBA DEL SISTEMA ---
# ==============================================================================
if __name__ == "__main__":
    # Creamos una lista con los diferentes objetos (Laptop y Servidor)
    equipos = [
        Laptop("Dell", "XPS 13", 16), 
        Servidor("HP", "ProLiant G10", 64)
    ]
    
    # Recorremos la lista ejecutando los métodos de forma polimórfica
    for e in equipos:
        e.arrancar()                 # Llama al método de la clase base
        e.mostrar_especificaciones()  # Llama al nuevo método agregado
        e.trabajar()                  # Aplica polimorfismo según el tipo de objeto
        print()                      # Espacio en blanco para separar la salida
    
    