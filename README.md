# Maximal y Closed Itemsets – Análisis de patrones de compra con Apriori

## Descripción

En esta práctica se ha implementado el algoritmo Apriori desde cero para obtener conjuntos frecuentes a partir de un dataset de transacciones.

A partir de estos conjuntos frecuentes, también se han calculado:

* maximal itemsets
* closed itemsets

El objetivo es entender cómo funcionan estos algoritmos y cómo se pueden aplicar para encontrar patrones en datos tipo cesta de la compra.


## Estructura del proyecto

```
proyecto/
│
├── data/
    └── dataset_compras.csv
├── generador_dataset.py
├── funciones.py
├── itemsets.py
└── main.py
```

* **generador_dataset.py**: genera un dataset y lo guarda en CSV en formato binario.
* **funciones.py**: contiene lo necesario para el algoritmo Apriori.
* **itemsets.py**: funciones para extraer maximal y closed itemsets.
* **main.py**: pipeline para ejecutar todo.


## Ejecución

Para ejecutar el programa:

```bash
python main.py
```

El script:

1. Genera un dataset automáticamente (se puede variar con un seed nuevo) y lo guarda en un CSV.
2. Ejecuta el algoritmo Apriori.
3. Calcula Maximal Frequent Itemsets.
4. Calcula Closed Frequent Itemsets.
5. Muestra todos los resultados.



## Metodología

### Dataset

Se ha generado un dataset sencillo con transacciones que simulan compras en un supermercado.

Los ítems utilizados son:

* huevos
* leche
* pan
* aceite
* pasta

Hemos tratado de generar ciertas reglas para darle peso a conjuntos de items que son más frecuentes, el propio algoritmo de generación del dataset está comentado, por si interesa revisar.


### Algoritmo Apriori

El algoritmo se ha implementado manualmente, sin usar librerías externas, tla y como pide el enunciado de la práctica. Los pasos del algoritmo son:

1. Obtener los conjuntos frecuentes de tamaño 1.
2. Generar candidatos de tamaño k a partir de los de tamaño k-1.
3. Poda de candidatos con subconjuntos no frecuentes.
4. Calculo del soporte.
5. Iteración hasta calcular todos los conjuntos frecuentes.


### Maximal itemsets

Un conjunto frecuente es maximal si no existe ningún superconjunto suyo que también sea frecuente. Para encontrarlos en nuestro dataset hemos desarrollado una función que lleva a cabo estos pasos:

1. Toma la lista de los conjuntos frecuentes de Apriori.
2. Itera para cada conjunto frecuente asumiendo inicialmente que es maximal y comprueba si existe otro conjunto frecuente que cumpla las siguientes condiciones:
    - Tener mayor número de items.
    - Ser un superconjunto del conjunto original.
3. Si cumple ambas condiciones marcamos el conjunto como no maximal y seguimos iterando.
4. Si no cumple alguna de ellas lo mantenemos como maximal, lo añadimos al diccionario de maximal itemsets y seguimos iterando. 
5. Después de iterar para todos los conjuntos frecuentes devolvemos el diccionario.

### Closed itemsets

Un conjunto frecuente es closed si no existe ningún superconjunto suyo con el mismo soporte. Para encontrarlos en nuestro dataset hemos desarrollado una función que lleva a cabo estos pasos:

1. Toma la lista de los conjuntos frecuentes de Apriori.
2. Itera para cada conjunto frecuente asumiendo inicialmente que es cerrado y comprueba si existe otro conjunto frecuente que cumpla las siguientes condiciones:
    - Tener mayor número de items.
    - Ser un superconjunto del conjunto original.
    - Tener el mismo valor del soporte.
3. Si cumple las tres condiciones marcamos el conjunto inicial como no cerrado y seguimos iterando. 
4. Si no cumple alguna de ellas lo mantenemos como cerrado, lo añadimos al diccionario de closed itemsets y seguimos iterando. 
5. Después de iterar para todos los conjuntos frecuentes devolvemos el diccionario.

---

## Notas

* No se han utilizado librerías externas de minería de datos
* Para el desarrollo de este proyecto se han utilizado agentes de asistencia como ChatGPT y la IA integrada de Visual Studio como apoyo puntual, principalmente para resolver dudas teóricas y mejorar el formato del código, así como para la redacción y el formato de este README.