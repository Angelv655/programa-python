# Matriz de inventario: [Código, Nombre, Stock actual, Stock mínimo requerido]
inventario = [
    ["A001", "Teclado",        12, 20],
    ["A002", "Mouse",          30, 25],
    ["A003", "Monitor",         5, 10],
    ["A004", "Cable HDMI",     15, 15],
    ["A005", "Memoria USB",     8, 30],
    ["A006", "Disco duro",      0,  5],
]


def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Devuelve la cantidad exacta a pedir de un artículo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def generar_lista_reabastecimiento(matriz):
    """Recorre la matriz y devuelve [(nombre, cantidad_a_pedir), ...]."""
    resultado = []
    for codigo, nombre, stock_actual, stock_minimo in matriz:
        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        resultado.append((nombre, cantidad))
    return resultado


def main():
    lista = generar_lista_reabastecimiento(inventario)

    print("LISTA DE REABASTECIMIENTO")
    print("-" * 35)
    for nombre, cantidad in lista:
        print(f"{nombre:<15} -> Pedir: {cantidad}")


main()