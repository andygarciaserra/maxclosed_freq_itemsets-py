
# Obtener los maximal itemsets (sin superconjuntos frecuentes)
def obtener_maximal_itemsets(todos_conjuntos_frecuentes):
    maximal_itemsets = {}

    conjuntos_frecuentes = list(todos_conjuntos_frecuentes.keys()) # lista conjuntos

    for conjunto in conjuntos_frecuentes:
        es_maximal = True # primero asumimos que es maximal

        for otro_conjunto in conjuntos_frecuentes:
            # si encontramos un superconjunto frecuente, no es maximal
            if len(otro_conjunto) > len(conjunto) and conjunto.issubset(otro_conjunto):
                es_maximal = False
                break

        if es_maximal:
            maximal_itemsets[conjunto] = todos_conjuntos_frecuentes[conjunto] # añadimos a maximal

    return maximal_itemsets # devolvemos diccionario maximals


#Obtener los closed itemsets (sin superconjuntos con mismo soporte)
def obtener_closed_itemsets(todos_conjuntos_frecuentes):
    closed_itemsets = {}

    conjuntos_frecuentes = list(todos_conjuntos_frecuentes.keys()) # lista conjuntos

    for conjunto in conjuntos_frecuentes:
        es_closed = True # primero asumimos closed
        soporte_conjunto = todos_conjuntos_frecuentes[conjunto] # soporte actual

        for otro_conjunto in conjuntos_frecuentes:
            # si existe superconjunto con mismo soporte, no es closed
            if len(otro_conjunto) > len(conjunto) and conjunto.issubset(otro_conjunto):
                
                soporte_otro = todos_conjuntos_frecuentes[otro_conjunto]

                if soporte_otro == soporte_conjunto:
                    es_closed = False
                    break

        if es_closed:
            closed_itemsets[conjunto] = soporte_conjunto # añadimos a closed

    return closed_itemsets # devolvemos diccionario closed