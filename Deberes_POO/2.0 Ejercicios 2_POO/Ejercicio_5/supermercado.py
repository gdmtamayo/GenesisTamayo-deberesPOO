# 1. ABSTRACCIÓN: Concepto general de cualquier producto en los estantes del supermercado.
class ProductoSupermercado:
    def __init__(self, nombre, costo_proveedor):
        self.nombre = nombre
        # ENCAPSULAMIENTO: Ocultamos el costo de compra original por estrategia comercial.
        self.__costo_proveedor = costo_proveedor 

    def calcular_precio_venta(self):
        print("Calculando el precio final para el cliente")

    # ENCAPSULAMIENTO: Método público para revisar el costo oculto de forma controlada.
    def mostrar_costo_interno(self):
        print("Costo de origen (Proveedor): $", self.__costo_proveedor)


# 2. HERENCIA: ProductoFresco hereda de ProductoSupermercado.
class ProductoFresco(ProductoSupermercado):
    def __init__(self, nombre, costo_proveedor, dias_caducidad):
        super().__init__(nombre, costo_proveedor)
        self.dias_caducidad = dias_caducidad

    # 3. POLIMORFISMO: Los frescos tienen poco margen de ganancia para venderse rápido antes de vencer.
    def calcular_precio_venta(self):
        precio_final = self._ProductoSupermercado__costo_proveedor * 1.15 # 15% de ganancia
        print(f"Producto Fresco (Perecedero): Precio sugerido al público: ${precio_final:.2f}")


class ProductoElectronica(ProductoSupermercado):
    def __init__(self, nombre, costo_proveedor, meses_garantia):
        super().__init__(nombre, costo_proveedor)
        self.meses_garantia = meses_garantia

    # 3. POLIMORFISMO: La electrónica lleva más margen por costos de garantía y almacenamiento.
    def calcular_precio_venta(self):
        precio_final = self._ProductoSupermercado__costo_proveedor * 1.40 # 40% de ganancia
        print(f"Producto de Electrónica: Precio sugerido al público (con garantía): ${precio_final:.2f}")


# =====================================================================
# 4. POLIMORFISMO EN ACCIÓN
# =====================================================================
inventario_pasillo = [
    ProductoFresco("Paquete de Fresas", 2.00, 5),
    ProductoElectronica("Licuadora de Mano", 20.00, 12)
]

for prod in inventario_pasillo:
    print("Artículo:", prod.nombre)
    prod.calcular_precio_venta()  # Polimorfismo: Cada tipo de producto calcula su margen diferente
    prod.mostrar_costo_interno()  # Acceso seguro al dato encapsulado
    print()
    