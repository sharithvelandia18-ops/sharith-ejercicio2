"""
Fase 5 - Ejercicio 2
Gestión de menú de restaurante con promociones.

Requisitos:
- Matriz con al menos 6 productos [Nombre, Categoría, Precio base].
- Función para calcular el precio final de un producto según las reglas de negocio.
- Descuento del 15% para productos de una categoría objetivo con precio base > umbral.
- Mostrar nombre, precio base y precio final.
"""

def calcular_precio_final(producto, categoria_objetivo, umbral_precio, porcentaje_descuento=0.15):
    """
    Calcula el precio final de un producto aplicando la promoción si corresponde.
    
    Parámetros:
    - producto (list): Lista con formato [nombre, categoria, precio_base]
    - categoria_objetivo (str): Categoría a la que aplica la promoción
    - umbral_precio (float): Umbral mínimo de precio base para aplicar descuento
    - porcentaje_descuento (float): Fracción de descuento a aplicar (0.15 = 15%)
    
    Retorna:
    - float: Precio final del producto
    """
    _nombre, categoria, precio_base = producto
    
    # Lógica de negocio:
    # 1. Pertenece a la categoría objetivo
    # 2. Precio base mayor al umbral establecido
    if categoria.strip().lower() == categoria_objetivo.strip().lower() and precio_base > umbral_precio:
        descuento = precio_base * porcentaje_descuento
        precio_final = precio_base - descuento
    else:
        # Se mantiene el precio base si no se cumplen las condiciones
        precio_final = precio_base
        
    return precio_final


def main():
    # Parámetros de la promoción
    CATEGORIA_PROMO = "Platos Fuertes"
    UMBRAL_PRECIO = 20000.0
    DESCUENTO = 0.15  # 15%

    # Matriz con al menos 6 productos [Nombre del producto, Categoría, Precio base]
    menu = [
        ["Hamburguesa Especial", "Platos Fuertes", 28000.0],
        ["Pizza Personal",       "Platos Fuertes", 18000.0],
        ["Costillas BBQ",        "Platos Fuertes", 35000.0],
        ["Limonada Natural",     "Bebidas",         8000.0],
        ["Cerveza Artesanal",    "Bebidas",        14000.0],
        ["Tiramisú Tradicional", "Postres",        15000.0],
        ["Ceviche de Camarón",   "Entradas",       24000.0]
    ]

    print("=" * 82)
    print("                      GESTIÓN DE MENÚ Y PROMOCIONES")
    print("=" * 82)
    print(f"Condiciones de la promoción:")
    print(f"- Categoría objetivo : {CATEGORIA_PROMO}")
    print(f"- Umbral de precio   : Mayor a ${UMBRAL_PRECIO:,.2f}")
    print(f"- Descuento aplicado : {DESCUENTO * 100:.0f}%\n")

    # Encabezado de la tabla de resultados
    encabezado = f"{'Producto':<24} | {'Categoría':<16} | {'Precio Base':<14} | {'Precio Final':<14} | {'Estado Promo'}"
    print("-" * len(encabezado))
    print(encabezado)
    print("-" * len(encabezado))

    # Recorrido de la matriz y cálculo de precios
    for producto in menu:
        nombre, categoria, precio_base = producto
        precio_final = calcular_precio_final(producto, CATEGORIA_PROMO, UMBRAL_PRECIO, DESCUENTO)
        
        # Determinar si aplicó el descuento para la visualización
        if precio_final < precio_base:
            estado_promo = "Aplica (-15%)"
        else:
            estado_promo = "Precio Regular"

        print(f"{nombre:<24} | {categoria:<16} | ${precio_base:>12,.2f} | ${precio_final:>12,.2f} | {estado_promo}")

    print("-" * len(encabezado))
    print("=" * 82)


if __name__ == "__main__":
    main()
