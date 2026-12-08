# Suma todos los números de una lista de forma recursiva.
# Caso base: una lista vacía suma 0.
def suma_lista(numeros):
    if not numeros:
        return 0
    return numeros[0] + suma_lista(numeros[1:])

# Devuelve un texto al revés.
# Caso base: un texto de 0 o 1 caracteres ya está invertido.
def invertir(texto):
    if len(texto) <= 1:
        return texto
    return invertir(texto[1:]) + texto[0]

# Indica si una palabra es palíndromo comparando la primera y la última letra.
# Caso base: con 0 o 1 letras es palíndromo.
def es_palindromo(palabra):
    palabra = palabra.lower()
    if len(palabra) <= 1:
        return True
    if palabra[0] != palabra[-1]:
        return False
    return es_palindromo(palabra[1:-1])

# Convierte un número decimal (entero positivo) a binario y lo devuelve como texto.
# Caso base: 0 y 1 se escriben igual en binario.
def decimal_a_binario(n):
    if n < 2:
        return str(n)
    return decimal_a_binario(n // 2) + str(n % 2)

# Busca el número mayor de una lista comparando el primero con el mayor del resto.
# Caso base: si solo hay un número, ese es el mayor.
def maximo(numeros):
    if len(numeros) == 1:
        return numeros[0]
    mayor_del_resto = maximo(numeros[1:])
    return numeros[0] if numeros[0] > mayor_del_resto else mayor_del_resto

if __name__ == "__main__":
    print("Suma de [4, 8, 15, 16, 23, 42]:", suma_lista([4, 8, 15, 16, 23, 42]))
    print("Suma de []:", suma_lista([]))
    print("'Python' al revés:", invertir("Python"))
    for palabra in ("Reconocer", "Radar", "Funcion"):
        print(f"¿'{palabra}' es palíndromo? {es_palindromo(palabra)}")
    for n in (0, 5, 10, 255):
        print(f"{n} en binario: {decimal_a_binario(n)}")
    print("Máximo de [3, 17, 9, 2]:", maximo([3, 17, 9, 2]))