from generador_dataset import generar_dataset, guardar_csv_binario, mostrar_transacciones
from funciones import cargar_transacciones, apriori
from itemsets import obtener_maximal_itemsets, obtener_closed_itemsets

# Función para mostrar itemsets con formato
def imprimir_itemsets(titulo, itemsets):
    print(f"\n{titulo}")
    print("-" * len(titulo))

    for conjunto, soporte in sorted(
        itemsets.items(),
        key=lambda x: (len(x[0]), sorted(x[0])) # formato
    ):
        print(f"{sorted(conjunto)} -> soporte: {soporte:.2f}") # formato ordenando items


def main():
    ruta_csv = "data/dataset_compras.csv"
    soporte_minimo = 0.3

    # 1. Generar dataset
    print("Generando dataset...\n")
    items, transacciones = generar_dataset()

    # 2. Mostrar transacciones generadas
    mostrar_transacciones(transacciones)

    # 3. Guardar dataset
    guardar_csv_binario(ruta_csv, items, transacciones)
    print(f"\nDataset guardado en {ruta_csv}\n")

    # 4. Cargar transacciones desde CSV
    transacciones = cargar_transacciones(ruta_csv)

    # 5. Ejecutar Apriori
    print("Ejecutando algoritmo Apriori...\n")
    conjuntos_frecuentes = apriori(transacciones, soporte_minimo)

    # 6. Obtener maximal y closed
    maximal_itemsets = obtener_maximal_itemsets(conjuntos_frecuentes)
    closed_itemsets = obtener_closed_itemsets(conjuntos_frecuentes)

    # 7. Mostrar resultados
    print(f"Soporte mínimo: {soporte_minimo:.2f}")
    print(f"Número de transacciones: {len(transacciones)}")

    imprimir_itemsets("FREQUENT ITEMSETS", conjuntos_frecuentes)
    imprimir_itemsets("MAXIMAL FREQUENT ITEMSETS", maximal_itemsets)
    imprimir_itemsets("CLOSED FREQUENT ITEMSETS", closed_itemsets)

if __name__ == "__main__":
    main()