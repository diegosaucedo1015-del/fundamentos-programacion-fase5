def calcular_precio_final(precio_base, categoria, categoria_objetivo, umbral_precio):
    """
    Calcula el precio final de un producto aplicando un 15 % de descuento
    si pertenece a la categoría objetivo y supera el umbral de precio base.
    """
    if categoria.strip().lower() == categoria_objetivo.strip().lower() and precio_base > umbral_precio:
        precio_final = precio_base * (1 - 0.15)
        aplico_promo = True
    else:
        precio_final = precio_base
        aplico_promo = False

    return precio_final, aplico_promo


def mostrar_reporte_menu(menu, categoria_objetivo, umbral_precio):
    print("=" * 72)
    print(f"PROMOCIÓN ACTIVA (15% DTO.): Categoría '{categoria_objetivo}' | Precio > ${umbral_precio:,.0f}")
    print("=" * 72)
    print(f"{'Producto':<24} {'Categoría':<14} {'Base':>10} {'Final':>10} {'Promo':>10}")
    print("-" * 72)

    for producto in menu:
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        precio_final, aplico_promo = calcular_precio_final(
            precio_base, categoria, categoria_objetivo, umbral_precio
        )
        estado_promo = "Sí (15%)" if aplico_promo else "No"

        print(f"{nombre:<24} {categoria:<14} ${precio_base:>9,.0f} ${precio_final:>9,.0f} {estado_promo:>10}")

    print("=" * 72)


def main():
    # Matriz: [Nombre del producto, Categoría, Precio base] (6 productos, varias categorías)
    menu_restaurante = [
        ["Hamburguesa Artesanal", "Platos Fuertes", 28000],
        ["Pasta Alfredo", "Platos Fuertes", 24000],
        ["Jugo Natural de Mora", "Bebidas", 7500],
        ["Limonada de Coco", "Bebidas", 11000],
        ["Torta de Chocolate", "Postres", 14000],
        ["Papas en Cascos", "Entradas", 12000],
    ]

    categoria_objetivo = "Platos Fuertes"
    umbral_precio = 25000

    mostrar_reporte_menu(menu_restaurante, categoria_objetivo, umbral_precio)


if __name__ == "__main__":
    main()
    