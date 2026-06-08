# Ejercicio 2: Útiles Escolares
# Temas: Abstracción, Encapsulamiento, Herencia y Polimorfismo

# 1. Abstracción: Representación de un útil escolar genérico con su nombre y costo de fabricación.
class UtilEscolar:
    def __init__(self, nombre, costo_fab):
        self.nombre = nombre
        # 2. Encapsulamiento: El precio de venta final está encapsulado para control interno.
        self.__precio_venta = costo_fab * 1.30  # Margen del 30% por defecto

    # Método abstracto para describir la función del útil
    def usar(self):
        print("El útil escolar se usa para estudiar.")

    # Método público para mostrar el precio encapsulado
    def mostrar_precio(self):
        print(f"Precio de venta de {self.nombre}: ${self.__precio_venta:.2f}")


# 3. Herencia: 'Cuaderno' hereda de 'UtilEscolar'
class Cuaderno(UtilEscolar):
    def __init__(self, nombre, costo_fab, numero_hojas):
        super().__init__(nombre, costo_fab)
        self.numero_hojas = numero_hojas

    # 4. Polimorfismo: Redefinimos el método 'usar' para Cuaderno
    def usar(self):
        print(f"Escribiendo apuntes en el cuaderno de {self.numero_hojas} hojas.")


# 3. Herencia: 'Lapicero' hereda de 'UtilEscolar'
class Lapicero(UtilEscolar):
    def __init__(self, nombre, costo_fab, color_tinta):
        super().__init__(nombre, costo_fab)
        self.color_tinta = color_tinta

    # 4. Polimorfismo: Redefinimos el método 'usar' para Lapicero
    def usar(self):
        print(f"Dibujando o escribiendo con tinta de color {self.color_tinta}.")


# --- Demostración del código (Prueba) ---
if __name__ == "__main__":
    utiles = [
        Cuaderno("Cuaderno Universitario", 2.00, 100),
        Lapicero("Lapicero Gel", 0.50, "Azul")
    ]

    for util in utiles:
        print("Útil:", util.nombre)
        util.usar()              # Polimorfismo en acción
        util.mostrar_precio()    # Encapsulamiento
        print("-" * 30)
        
    