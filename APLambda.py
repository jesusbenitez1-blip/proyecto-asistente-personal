from functools import reduce

# Lambda que aplica el 21 % de IVA a un precio.
con_iva = lambda precio: round(precio * 1.21, 2)

# Lambda que une un nombre y un apellido en un solo texto.
nombre_completo = lambda nombre, apellido: f"{nombre} {apellido}"

# Lambda que indica si una nota está aprobada.
aprobado = lambda nota: nota >= 5

# Lambda que devuelve el mayor de dos números.
mayor = lambda a, b: a if a > b else b

if __name__ == "__main__":
    print("10 € con IVA:", con_iva(10))
    print("Nombre completo:", nombre_completo("Lucía", "Martín"))
    print("¿Un 4,9 aprueba?", aprobado(4.9))
    print("Mayor entre 12 y 7:", mayor(12, 7))

    precios = [3.50, 12.00, 0.99, 45.20]
    print("Precios con IVA (map):", list(map(con_iva, precios)))

    notas = [6.5, 3.2, 9.1, 4.9, 5.0]
    print("Notas aprobadas (filter):", list(filter(aprobado, notas)))

    productos = [("teclado", 25.90), ("ratón", 12.50), ("monitor", 149.00)]
    print("Productos por precio (sorted):", sorted(productos, key=lambda p: p[1]))

    palabras = ["sol", "ordenador", "casa", "programación"]
    print("Palabras de más corta a más larga:", sorted(palabras, key=lambda p: len(p)))

    print("Mayor de la lista (reduce):", reduce(mayor, [8, 3, 21, 14]))