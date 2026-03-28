import csv
from itertools import combinations

# Leer transacciones dado CSV binario
def cargar_transacciones(ruta_csv):
    transacciones = []

    with open(ruta_csv, "r", encoding="utf-8") as f:
        lector = csv.DictReader(f)

        for fila in lector:
            transaccion = set() # inicializamos

            for articulo, valor in fila.items():
                if int(valor) == 1:
                    transaccion.add(articulo) # añadimos artículo si es 1

            transacciones.append(transaccion) # añadimos transacción a lista

    return transacciones # devolvemos lista


# Calcular soporte de conjuntos
def obtener_soporte(conjunto_articulos, transacciones):
    conteo = 0

    for transaccion in transacciones:
        if conjunto_articulos.issubset(transaccion):
            conteo += 1 # contamos número de transacciones con el conjunto

    return conteo / len(transacciones) # devolvemos soporte = frecuencia / total


# Conjuntos frecuentes de tamaño 1
def obtener_L1(transacciones, soporte_minimo):
    articulos = set()

    for transaccion in transacciones:
        articulos.update(transaccion) # items únicos (artículos)

    conjuntos_frecuentes = {}

    for articulo in articulos:
        conjunto_articulos = frozenset([articulo])
        soporte = obtener_soporte(set(conjunto_articulos), transacciones) # calculamos soporte

        if soporte >= soporte_minimo: # si soporte supera umbral
            conjuntos_frecuentes[conjunto_articulos] = soporte # añadimos items frecuentes

    return conjuntos_frecuentes # devolvemos conjuntos frecuentes (diccionario item -> soporte)


# Generar nuevos candidatos a frecuentes dados los frecuentes de tamaño k-1
def generar_candidatos(conjuntos_frecuentes_previos, k):
    conjuntos_previos = list(conjuntos_frecuentes_previos.keys())
    candidatos = set()

    for i in range(len(conjuntos_previos)):
        for j in range(i + 1, len(conjuntos_previos)):
            conjunto_union = conjuntos_previos[i] | conjuntos_previos[j] # unión de conjuntos

            if len(conjunto_union) == k:
                candidatos.add(conjunto_union) # comprobamos tamaño y añadimos

    return candidatos


# Poda candidatos con subconjuntos no frecuentes (propiedad antimonótona)
def podar_candidatos(candidatos, conjuntos_frecuentes_previos, k):
    candidatos_podados = set()

    claves_frecuentes_previas = set(
        conjuntos_frecuentes_previos.keys() # claves de subconjuntos
    )

    for candidato in candidatos:
        todos_subconjuntos_frecuentes = True

        for subconjunto in combinations(candidato, k - 1): # comprobamos subconjuntos
            if frozenset(subconjunto) not in claves_frecuentes_previas: 
                todos_subconjuntos_frecuentes = False 
                break

        if todos_subconjuntos_frecuentes: # si todos subconjuntos frecuentes, mantenemos candidato
            candidatos_podados.add(candidato)

    return candidatos_podados


# Algoritmo Apriori
def apriori(transacciones, soporte_minimo=0.3):
    todos_conjuntos_frecuentes = {}

    # Conjuntos frecuentes tamaño 1
    conjuntos_actuales = obtener_L1(transacciones, soporte_minimo)
    todos_conjuntos_frecuentes.update(conjuntos_actuales)

    k = 2 # preparamos siguiente iteración

    # Iteramos aumentando tamaño y encontrando itemsets frecuentes
    while conjuntos_actuales:
        candidatos = generar_candidatos(conjuntos_actuales, k) # generamos candidatos
        candidatos = podar_candidatos(candidatos, conjuntos_actuales, k) # podamos

        nuevos_conjuntos = {}

        for candidato in candidatos:
            soporte = obtener_soporte(
                set(candidato), transacciones # calculamos soporte de candidatos
            )

            if soporte >= soporte_minimo: # si cumple umbral, añadimos a frecuentes
                nuevos_conjuntos[candidato] = soporte

        conjuntos_actuales = nuevos_conjuntos
        todos_conjuntos_frecuentes.update(conjuntos_actuales)
        k += 1

    return todos_conjuntos_frecuentes # devolvemos todos los conjuntos frecuentes