# ==============================================================================
# 1. ABSTRACCIÓN: Clase base 'ArticuloVestimenta' para gestionar prendas de la tienda.
# ==============================================================================
class ArticuloVestimenta:
    def __init__(self, marca, precio, talla):  # AGREGADO 1: Atributo público 'talla'
        self.marca = marca
        self.talla = talla
        self.__precio_final = precio            # 2. ENCAPSULAMIENTO: Atributo privado.

    def aplicar_descuento(self):
        self.__precio_final *= 0.90  # Reduce el 10%

    # AGREGADO 2: Nuevo método para actualizar el precio base de forma controlada
    def cambiar_precio_base(self, nuevo_precio):
        self.__precio_final = nuevo_precio
        print(f"El precio de {self.marca} se ha actualizado a ${self.__precio_final:.2f}")

    def mostrar(self):
        print(f"Marca: {self.marca} | Talla: {self.talla} | Precio Neto: ${self.__precio_final:.2f}")

# ==============================================================================
# 3. HERENCIA: 'Camisa' hereda de 'ArticuloVestimenta'
# ==============================================================================
class Camisa(ArticuloVestimenta):
    def mostrar(self):  # 4. POLIMORFISMO
        super().mostrar()
        print("Detalle: Prenda superior con botones.")

# ==============================================================================
# 3. HERENCIA: 'Zapato' hereda de 'ArticuloVestimenta'
# ==============================================================================
class Zapato(ArticuloVestimenta):
    def mostrar(self):  # 4. POLIMORFISMO
        super().mostrar()
        print("Detalle: Calzado con suela de goma.")

# --- Prueba ---
if __name__ == "__main__":
    carrito = [Camisa("Zara", 30.00, "M"), Zapato("Nike", 80.00, "42")]
    for item in carrito:
        item.aplicar_descuento()
        item.mostrar()         # Polimorfismo
        print()
        