# =============================================================================
# Fundamentos de Programación - Código: 213022
# Fase 5 - Evaluación Final POA
# Problema 2: Gestión de Precios del Menú de Restaurante
# Autor: Yeifre Julian Sonett Gomez
# Fecha: Mayo de 2026
# =============================================================================

# ---- DATOS INICIALES --------------------------------------------------------
# Matriz con al menos 6 productos: [Nombre, Categoría, Precio Base]
menu = [
    ["Bandeja Paisa",       "Plato Fuerte",  35000],
    ["Ajiaco Santafereño",  "Plato Fuerte",  28000],
    ["Empanadas (x3)",      "Entrada",       12000],
    ["Limonada de Coco",    "Bebida",         9000],
    ["Sancocho de Gallina", "Plato Fuerte",  32000],
    ["Patacones con Hogao", "Entrada",       14000],
    ["Jugo de Lulo",        "Bebida",         7500],
    ["Filete de Trucha",    "Plato Fuerte",  42000],
]

# ---- PARÁMETROS DE LA PROMOCIÓN --------------------------------------------
CATEGORIA_OBJETIVO = "Plato Fuerte"   # Categoría que recibe el descuento
PRECIO_UMBRAL      = 30000             # Precio mínimo para aplicar descuento
DESCUENTO          = 0.15              # 15 % de descuento


# ---- MÓDULO (FUNCIÓN) -------------------------------------------------------
def calcular_precio_final(nombre, categoria, precio_base,
                          cat_objetivo, umbral, pct_descuento):
    """
    Calcula el precio final de un producto aplicando la lógica de promoción.

    Parámetros:
        nombre        (str)   : Nombre del producto.
        categoria     (str)   : Categoría del producto.
        precio_base   (float) : Precio base del producto en pesos.
        cat_objetivo  (str)   : Categoría que recibe el descuento.
        umbral        (float) : Precio mínimo para aplicar el descuento.
        pct_descuento (float) : Porcentaje de descuento (ej. 0.15 = 15%).

    Retorna:
        tuple: (precio_final (float), descuento_aplicado (bool))
    """
    if categoria == cat_objetivo and precio_base > umbral:
        precio_final      = precio_base * (1 - pct_descuento)
        descuento_aplicado = True
    else:
        precio_final      = precio_base
        descuento_aplicado = False

    return precio_final, descuento_aplicado


# ---- PROGRAMA PRINCIPAL -----------------------------------------------------
def main():
    print("=" * 65)
    print("   RESTAURANTE SABORES DE COLOMBIA")
    print("   Informe de Precios con Promoción Activa")
    print(f"   Promoción: {int(DESCUENTO * 100)}% dto. en '{CATEGORIA_OBJETIVO}'"
          f" con precio base > ${PRECIO_UMBRAL:,.0f}")
    print("=" * 65)
    print(f"{'Producto':<25} {'Categoría':<16} {'Precio Base':>12}"
          f" {'Precio Final':>12} {'Dto.':>6}")
    print("-" * 65)

    total_ahorrado = 0

    for fila in menu:
        nombre      = fila[0]
        categoria   = fila[1]
        precio_base = fila[2]

        precio_final, aplicado = calcular_precio_final(
            nombre, categoria, precio_base,
            CATEGORIA_OBJETIVO, PRECIO_UMBRAL, DESCUENTO
        )

        ahorro = precio_base - precio_final
        total_ahorrado += ahorro

        etiqueta_dto = "SÍ" if aplicado else "NO"

        print(f"{nombre:<25} {categoria:<16} ${precio_base:>10,.0f}"
              f" ${precio_final:>10,.0f} {etiqueta_dto:>6}")

    print("-" * 65)
    print(f"{'Total ahorrado en productos con promoción:':<54}"
          f" ${total_ahorrado:>8,.0f}")
    print("=" * 65)


# ---- PUNTO DE ENTRADA -------------------------------------------------------
if __name__ == "__main__":
    main()
