def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


inventario = [
    ["A001", "Teclado", 5, 10],
    ["A002", "Mouse", 15, 10],
    ["A003", "Monitor", 3, 8],
    ["A004", "Impresora", 7, 7],
    ["A005", "Memoria USB", 2, 5]
]

print("LISTA DE REABASTECIMIENTO")
print("-" * 40)

for articulo in inventario:
    cantidad = calcular_pedido(articulo[2], articulo[3])

    print(f"Artículo: {articulo[1]}")
    print(f"Cantidad a pedir: {cantidad}")
    print("-" * 40)