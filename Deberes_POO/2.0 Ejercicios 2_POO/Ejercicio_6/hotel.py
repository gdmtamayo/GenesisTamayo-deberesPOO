# ==============================================================================
# 1. ABSTRACCIÓN: Clase base 'Habitacion' que abstrae el control de dormitorios.
# ==============================================================================
class Habitacion:
    def __init__(self, numero, piso):  # AGREGADO 1: Atributo público 'piso'
        self.numero = numero
        self.piso = piso
        self.__ocupada = False          # 2. ENCAPSULAMIENTO: Atributo privado.

    def check_in(self):
        self.__ocupada = True
        print(f"Habitación {self.numero} reservada.")

    # AGREGADO 2: Nuevo método para liberar la habitación de forma segura
    def check_out(self):
        self.__ocupada = False
        print(f"Habitación {self.numero} ahora está libre.")

    def mostrar_info(self):
        print(f"Habitación: {self.numero} | Piso: {self.piso} | ¿Ocupada?: {self.__ocupada}")

    def servicio(self):
        pass

# ==============================================================================
# 3. HERENCIA: 'HabitacionSuite' hereda de 'Habitacion'
# ==============================================================================
class HabitacionSuite(Habitacion):
    def servicio(self):  # 4. POLIMORFISMO
        self.mostrar_info()
        print("Servicio Premium: Incluye acceso a Jacuzzi y desayuno a la habitación.")

# ==============================================================================
# 3. HERENCIA: 'HabitacionEstandar' hereda de 'Habitacion'
# ==============================================================================
class HabitacionEstandar(Habitacion):
    def servicio(self):  # 4. POLIMORFISMO
        self.mostrar_info()
        print("Servicio Básico: Incluye Wifi de alta velocidad y TV por cable.")

# --- Prueba ---
if __name__ == "__main__":
    hotel = [HabitacionSuite(101, 1), HabitacionEstandar(205, 2)]
    hotel[0].check_in()        # Ocupamos la primera habitación
    print()
    for h in hotel:
        h.servicio()           # Polimorfismo
        print("-" * 30)
        
    