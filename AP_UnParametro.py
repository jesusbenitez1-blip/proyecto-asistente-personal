# Convierte una temperatura de grados Celsius a Kelvin.
def celsius_a_kelvin(celsius):
    return round(celsius + 273.15, 2)

# Indica si un número entero es primo (True) o no (False).
def es_primo(numero):
    if numero < 2:
        return False
    for divisor in range(2, int(numero ** 0.5) + 1):
        if numero % divisor == 0:
            return False
    return True

# Devuelve cuántas palabras tiene una frase.
def contar_palabras(frase):
    return len(frase.split())

# Quita los espacios sobrantes de un nombre y pone en mayúscula cada palabra.
def formatear_nombre(nombre):
    return " ".join(nombre.split()).title()

# Devuelve la letra del DNI que corresponde a un número de 8 cifras.
def letra_dni(numero):
    letras = "TRWAGMYFPDXBNJZSQVHLCKE"
    return letras[numero % 23]

if __name__ == "__main__":
    for grados in (0, 25, -40):
        print(f"{grados} ºC = {celsius_a_kelvin(grados)} K")
    for n in (1, 2, 15, 17, 97):
        print(f"¿{n} es primo? {es_primo(n)}")
    print("Palabras en 'hoy toca repasar funciones':", contar_palabras("hoy toca repasar funciones"))
    print("Palabras en una frase vacía:", contar_palabras(""))
    print("Nombre formateado:", formatear_nombre("  maría   lópez "))
    print("Letra del DNI 12345678:", letra_dni(12345678))