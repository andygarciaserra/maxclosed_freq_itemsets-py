import csv
import random

def generar_dataset(
    num_transacciones=20,
    semilla=55,
    items=None,
    patrones=None,
    pesos=None,
    prob_anadir=0.30,
    prob_quitar=0.10
):
    # Valores por defecto para items, patrones y pesos
    if items is None:
        items = ["huevos", "leche", "pan", "aceite", "pasta"]

    if patrones is None:
        patrones = [
            ["leche", "pan"],
            ["leche", "pan", "huevos"],
            ["pasta", "aceite"],
            ["pan", "aceite"],
            ["leche", "huevos"],
            ["leche", "pan", "pasta"]
        ]

    if pesos is None:
        pesos = [25, 20, 15, 10, 10, 20]

    # Inicializamos seed y transacciones
    random.seed(semilla)
    transacciones = []

    for _ in range(num_transacciones):

        # GEneramos un patrón de compra inicial en base a los patrones predefinidos
        base = random.choices(patrones, weights=pesos, k=1)[0]
        transaccion = set(base)

        # Si no superamos aleatoriamente el umbral de añadir un item, definimos candidatos de añadir
        if random.random() < prob_anadir:
            candidatos = [item for item in items if item not in transaccion]

            # Si hemos cumplido el umbral (no hemos superado), añadimos un producto al azar de los
            # que quedan
            if candidatos:
                transaccion.add(random.choice(candidatos))

        # Si no superamos aleatoriamente el umbral de quitar un item, quitamos uno aleatorio siempre
        # que tengamos como mínimo 1 elemento.
        if random.random() < prob_quitar and len(transaccion) > 1:
            transaccion.remove(random.choice(list(transaccion)))

        # Añadimos reglas de asociación adicionales para generar transacciones más realistas
        if "pasta" in transaccion and "aceite" not in transaccion and random.random() < 0.7:
            transaccion.add("aceite") # probabilidad alta

        if "huevos" in transaccion and "leche" not in transaccion and random.random() < 0.5:
            transaccion.add("leche") # probabilidad media

        if "leche" in transaccion and "pan" not in transaccion and random.random() < 0.6:
            transaccion.add("pan") # probabilidad media-alta

        transacciones.append(transaccion)

    # Devolvemos conjunto de items y transacciones generadas
    return items, transacciones


# Función para guardar dataset en formato CSV binario
def guardar_csv_binario(nombre_fichero, items, transacciones):
    with open(nombre_fichero, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(items) # cabecera
        for t in transacciones:
            fila = [1 if item in t else 0 for item in items] # binario
            writer.writerow(fila) # escribe fila

# Función para mostrar transacciones 
def mostrar_transacciones(transacciones):
    for i, t in enumerate(transacciones, start=1):
        print(f"T{i:02d}: {sorted(t)}") # formato ordenando items