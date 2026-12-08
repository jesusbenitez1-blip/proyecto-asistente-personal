# Añade un elemento a la lista de la compra solo si no estaba ya (sin mirar mayúsculas).
def anadir_a_lista(lista, elemento):
    if elemento.lower() not in [e.lower() for e in lista]:
        lista.append(elemento)
    return lista

# Cuenta cuántas veces aparece cada palabra de un texto y lo devuelve en un diccionario.
def contar_frecuencias(texto):
    frecuencias = {}
    for palabra in texto.lower().split():
        frecuencias[palabra] = frecuencias.get(palabra, 0) + 1
    return frecuencias

# Agrupa una lista de nombres en un diccionario {letra inicial: [nombres]}.
def agrupar_por_inicial(nombres):
    grupos = {}
    for nombre in nombres:
        inicial = nombre[0].upper()
        grupos.setdefault(inicial, []).append(nombre)
    return grupos

# Recibe un carrito {producto: (precio, unidades)} y devuelve el importe total.
def total_carrito(carrito):
    return round(sum(precio * unidades for precio, unidades in carrito.values()), 2)

# Recorre un diccionario {ciudad: temperatura} y devuelve la ciudad más calurosa.
def ciudad_mas_calurosa(temperaturas):
    mejor_ciudad = None
    for ciudad, grados in temperaturas.items():
        if mejor_ciudad is None or grados > temperaturas[mejor_ciudad]:
            mejor_ciudad = ciudad
    return mejor_ciudad

if __name__ == "__main__":
    compra = ["Pan", "Leche"]
    anadir_a_lista(compra, "Huevos")
    anadir_a_lista(compra, "pan")
    print("Lista de la compra:", compra)

    print("Frecuencias:", contar_frecuencias("el gato y el perro y el pez"))
    print("Por inicial:", agrupar_por_inicial(["Ana", "Alberto", "Bea", "carla", "Carlos"]))

    carrito = {"manzanas": (0.40, 6), "agua": (0.65, 2), "queso": (4.20, 1)}
    print("Total del carrito:", total_carrito(carrito), "€")
    print("Total de un carrito vacío:", total_carrito({}), "€")

    temperaturas = {"Sevilla": 31, "Bilbao": 19, "Madrid": 27}
    print("Ciudad más calurosa:", ciudad_mas_calurosa(temperaturas))
    print("Sin datos:", ciudad_mas_calurosa({}))