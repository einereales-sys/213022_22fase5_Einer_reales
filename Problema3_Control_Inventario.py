# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programacion | Codigo: 213022
# Fase 5 - Evaluacion Final POA
# Estudiante: Einer Reales Turizo | Grupo: 213022-22
# Problema 3: Control de inventario

# Matriz: [codigo, nombre, stock_actual, stock_minimo_requerido]
inventario = [
    [101, "Arroz", 10, 25],
    [102, "Azucar", 30, 20],
    [103, "Aceite", 5, 15],
    [104, "Leche", 8, 20],
    [105, "Harina", 12, 18]
]

def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """Retorna la cantidad necesaria para alcanzar el stock minimo."""
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0

def generar_informe(matriz_inventario):
    """Muestra el nombre de cada articulo y la cantidad que debe solicitarse."""
    print("\n========== INFORME DE REABASTECIMIENTO ==========")
    print("{:<10} {:<15} {:>15}".format("Codigo", "Articulo", "Cantidad a pedir"))
    print("-" * 43)

    for articulo in matriz_inventario:
        codigo, nombre, stock_actual, stock_minimo = articulo
        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print("{:<10} {:<15} {:>15}".format(codigo, nombre, cantidad))

    print("-" * 43)
    print("Fin del informe.")

if __name__ == "__main__":
    generar_informe(inventario)
