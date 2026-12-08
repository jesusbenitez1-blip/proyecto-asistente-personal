import math

# Pide un número por teclado hasta que sea válido (admite coma decimal).
# Con los parámetros opcionales se puede pedir un entero y fijar un mínimo y un máximo.
def leer_numero(mensaje, entero=False, minimo=None, maximo=None):
    while True:
        texto = input(mensaje).strip().replace(",", ".")
        try:
            valor = int(texto) if entero else float(texto)
        except ValueError:
            print("  [!] Eso no es un número válido.")
            continue
        if minimo is not None and valor < minimo:
            print(f"  [!] Debe ser como mínimo {minimo}.")
        elif maximo is not None and valor > maximo:
            print(f"  [!] Debe ser como máximo {maximo}.")
        else:
            return valor

# Pide un texto. Si es obligatorio, no acepta que se deje vacío.
def leer_texto(mensaje, obligatorio=True):
    while True:
        texto = input(mensaje).strip()
        if texto or not obligatorio:
            return texto
        print("  [!] Este campo no puede quedar vacío.")

# Pide varios números separados por espacios y los devuelve en una lista.
# Repite la pregunta si hay algún valor que no es número o que está por debajo del mínimo.
def leer_lista(mensaje, minimo=None):
    while True:
        partes = input(mensaje).replace(",", ".").split()
        try:
            numeros = [float(p) for p in partes]
        except ValueError:
            print("  [!] Escribe solo números separados por espacios.")
            continue
        if not numeros:
            print("  [!] Escribe al menos un número.")
        elif minimo is not None and any(n < minimo for n in numeros):
            print(f"  [!] Todos los números deben ser como mínimo {minimo}.")
        else:
            return numeros

# Hace una pregunta de sí o no y devuelve True si se responde "s".
def confirmar(mensaje):
    while True:
        respuesta = input(mensaje).strip().lower()
        if respuesta in ("s", "si", "sí"):
            return True
        if respuesta in ("n", "no"):
            return False
        print("  [!] Responde s o n.")

# Función sin parámetros: muestra el menú principal del asistente.
def mostrar_menu_principal():
    print("\n" + "=" * 36)
    print("        MI ASISTENTE PERSONAL")
    print("=" * 36)
    print("  1. Gestión de compras")
    print("  2. Gestión económica")
    print("  3. Conversores")
    print("  4. Agenda de contactos")
    print("  5. Gestión de productos")
    print("  6. Utilidades matemáticas")
    print("  7. Análisis de información")
    print("  8. Salir")

# Muestra un submenú con las opciones recibidas por *args y devuelve el número elegido.
# Si volver es True se añade la opción 0 para regresar al menú anterior.
def submenu(titulo, *opciones, volver=True):
    print(f"\n--- {titulo} ---")
    for numero, texto in enumerate(opciones, start=1):
        print(f"  {numero}. {texto}")
    if volver:
        print("  0. Volver")
    minimo = 0 if volver else 1
    return leer_numero("Opción: ", entero=True, minimo=minimo, maximo=len(opciones))

# Tipos de IVA que existen en España.
TIPOS_IVA = {"General (21 %)": 21, "Reducido (10 %)": 10, "Superreducido (4 %)": 4}

# Calcula el ticket de una compra: los precios llegan por *args y el descuento
# y el IVA son opcionales. Devuelve cuatro resultados: subtotal, ahorro, IVA y total.
def calcular_ticket(*precios, descuento=0, iva=21):
    subtotal = sum(precios)
    ahorro = subtotal * descuento / 100
    importe_iva = (subtotal - ahorro) * iva / 100
    total = subtotal - ahorro + importe_iva
    return round(subtotal, 2), round(ahorro, 2), round(importe_iva, 2), round(total, 2)

# Separa un precio que ya incluye IVA en su base y la parte de impuesto. Devuelve ambos.
def quitar_iva(precio_con_iva, iva=21):
    base = precio_con_iva / (1 + iva / 100)
    return round(base, 2), round(precio_con_iva - base, 2)

# Recibe el presupuesto y los gastos por categoría con **kwargs (categoria=importe).
# Devuelve el total gastado, el dinero que sobra (negativo si falta) y la categoría que más gasta.
def resumen_presupuesto(presupuesto, **gastos):
    total = sum(gastos.values())
    categoria_mayor = max(gastos.items(), key=lambda g: g[1])[0] if gastos else None
    return round(total, 2), round(presupuesto - total, 2), categoria_mayor

# Reparte una cuenta entre varias personas; la propina en % es opcional.
# Devuelve lo que paga cada persona y el total con la propina incluida.
def dividir_cuenta(total, personas, propina=0):
    total_final = total * (1 + propina / 100)
    return round(total_final / personas, 2), round(total_final, 2)

# Calcula cuántos meses hacen falta para llegar a un objetivo ahorrando una cantidad fija al mes.
def meses_para_ahorrar(objetivo, ahorro_mensual):
    return math.ceil(objetivo / ahorro_mensual)

# Conversores de temperatura: cada uno guarda (función lambda, unidad del resultado, valor mínimo posible).
CONVERSORES_TEMPERATURA = {
    "Celsius -> Fahrenheit": (lambda c: c * 9 / 5 + 32, "ºF", -273.15),
    "Fahrenheit -> Celsius": (lambda f: (f - 32) * 5 / 9, "ºC", -459.67),
    "Celsius -> Kelvin": (lambda c: c + 273.15, "K", -273.15),
}

# Conversores de distancia: misma estructura, las distancias no pueden ser negativas.
CONVERSORES_DISTANCIA = {
    "Kilómetros -> Millas": (lambda km: km / 1.609344, "millas", 0),
    "Millas -> Kilómetros": (lambda mi: mi * 1.609344, "km", 0),
    "Metros -> Pies": (lambda m: m * 3.28084, "pies", 0),
}

# Descompone una cantidad de minutos en días, horas y minutos. Devuelve los tres valores.
def desglosar_minutos(minutos):
    dias, resto = divmod(minutos, 1440)
    horas, mins = divmod(resto, 60)
    return dias, horas, mins

# Pasa un tiempo a segundos totales; los minutos y los segundos son opcionales.
def a_segundos(horas, minutos=0, segundos=0):
    return horas * 3600 + minutos * 60 + segundos

# Lambda que comprueba si un teléfono tiene exactamente 9 cifras.
telefono_valido = lambda telefono: telefono.isdigit() and len(telefono) == 9

# Función sin parámetros: devuelve la agenda de partida {nombre: {datos}}.
def agenda_inicial():
    return {
        "Marta Gil": {"telefono": "654321987", "ciudad": "Valencia", "email": "marta@correo.es"},
        "Iván Ruiz": {"telefono": "699887766", "ciudad": "Sevilla"},
        "Bea Torres": {"telefono": "612345678", "ciudad": "Bilbao"},
        "Óscar León": {"telefono": "677001122", "ciudad": "Alicante", "email": "oscar@correo.es"},
    }

# Añade un contacto con su teléfono; los datos extra (ciudad, email...) llegan por **kwargs.
# Devuelve False si ya existía un contacto con ese nombre.
def anadir_contacto(agenda, nombre, telefono, **extras):
    if nombre.lower() in (n.lower() for n in agenda):
        return False
    agenda[nombre] = {"telefono": telefono, **extras}
    return True

# Devuelve los contactos cuyo nombre o teléfono contienen el texto buscado.
def buscar_contactos(agenda, texto):
    texto = texto.lower()
    return {nombre: datos for nombre, datos in agenda.items()
            if texto in nombre.lower() or texto in datos["telefono"]}

# Devuelve el texto en minúsculas y sin tildes, para usarlo solo al ordenar.
def quitar_tildes(texto):
    texto = texto.lower()
    cambios = {"á": "a", "é": "e", "í": "i", "ó": "o", "ú": "u", "ü": "u"}
    for con_tilde, sin_tilde in cambios.items():
        texto = texto.replace(con_tilde, sin_tilde)
    return texto

# Devuelve los contactos ordenados por nombre o por otro campo (ciudad...), en orden normal o inverso.
def ordenar_contactos(agenda, campo="nombre", inverso=False):
    if campo == "nombre":
        clave = lambda contacto: quitar_tildes(contacto[0])
    else:
        clave = lambda contacto: quitar_tildes(contacto[1].get(campo, ""))
    return sorted(agenda.items(), key=clave, reverse=inverso)

# Función sin parámetros: devuelve el inventario de partida como lista de diccionarios.
def inventario_inicial():
    return [
        {"codigo": "A01", "nombre": "Cuaderno A4", "precio": 2.95, "stock": 40},
        {"codigo": "A02", "nombre": "Bolígrafo azul", "precio": 0.80, "stock": 3},
        {"codigo": "B01", "nombre": "Calculadora", "precio": 14.50, "stock": 6},
        {"codigo": "B02", "nombre": "Memoria USB 64GB", "precio": 9.99, "stock": 0},
    ]

# Devuelve el producto que tiene ese código, o None si no existe.
def producto_por_codigo(inventario, codigo):
    for producto in inventario:
        if producto["codigo"] == codigo.upper():
            return producto
    return None

# Devuelve una lista con los productos cuyo código o nombre contienen el texto.
def buscar_productos(inventario, texto):
    texto = texto.lower()
    return [p for p in inventario if texto in p["codigo"].lower() or texto in p["nombre"].lower()]

# Registra un producto nuevo (el stock es opcional). Devuelve False si el código ya existe.
def registrar_producto(inventario, codigo, nombre, precio, stock=0):
    if producto_por_codigo(inventario, codigo):
        return False
    inventario.append({"codigo": codigo.upper(), "nombre": nombre, "precio": precio, "stock": stock})
    return True

# Suma unidades (cantidad positiva) o las resta (negativa) al stock de un producto.
# Devuelve dos resultados: si se ha podido hacer y un mensaje que lo explica.
def cambiar_stock(inventario, codigo, cantidad):
    producto = producto_por_codigo(inventario, codigo)
    if producto is None:
        return False, "No existe ningún producto con ese código."
    if producto["stock"] + cantidad < 0:
        return False, f"Solo quedan {producto['stock']} unidades."
    producto["stock"] += cantidad
    return True, f"Stock de {producto['nombre']}: {producto['stock']} unidades."

# Devuelve los productos con menos unidades que el mínimo indicado (5 si no se indica).
def stock_bajo(inventario, minimo=5):
    return list(filter(lambda p: p["stock"] < minimo, inventario))

# Calcula lo que vale todo el almacén sumando precio x stock de cada producto.
def valor_inventario(inventario):
    return round(sum(p["precio"] * p["stock"] for p in inventario), 2)

# Calcula el factorial de n de forma recursiva.
# Caso base: el factorial de 0 y de 1 es 1.
def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

# Devuelve el término n de la sucesión de Fibonacci de forma recursiva.
# Guarda los términos ya calculados en "memoria" para no repetir cálculos.
# Caso base: los términos 0 y 1 valen 0 y 1.
def fibonacci(n, memoria=None):
    if memoria is None:
        memoria = {}
    if n <= 1:
        return n
    if n not in memoria:
        memoria[n] = fibonacci(n - 1, memoria) + fibonacci(n - 2, memoria)
    return memoria[n]

# Calcula el máximo común divisor con el algoritmo de Euclides de forma recursiva.
# Caso base: cuando b es 0, el MCD es a.
def mcd(a, b):
    if b == 0:
        return a
    return mcd(b, a % b)

# Calcula las estadísticas de una lista de números.
# Devuelve cuatro resultados: mínimo, máximo, media y mediana.
def estadisticas(numeros):
    ordenados = sorted(numeros)
    cantidad = len(ordenados)
    mitad = cantidad // 2
    if cantidad % 2:
        mediana = ordenados[mitad]
    else:
        mediana = (ordenados[mitad - 1] + ordenados[mitad]) / 2
    return ordenados[0], ordenados[-1], round(sum(ordenados) / cantidad, 2), round(mediana, 2)

# Filtros disponibles: cada uno guarda (función lambda, si necesita un valor de referencia).
FILTROS = {
    "Mayores que un valor": (lambda x, ref: x > ref, True),
    "Menores que un valor": (lambda x, ref: x < ref, True),
    "Números pares": (lambda x, ref: x % 2 == 0, False),
    "Números positivos": (lambda x, ref: x > 0, False),
}

# Devuelve los números de la lista que cumplen la condición recibida.
def filtrar(numeros, condicion, referencia=0):
    return [x for x in numeros if condicion(x, referencia)]