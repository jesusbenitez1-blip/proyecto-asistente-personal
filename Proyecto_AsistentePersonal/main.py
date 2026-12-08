import funciones as fn

# Muestra los tipos de IVA y devuelve el porcentaje que elija el usuario.
def elegir_iva():
    nombres = list(fn.TIPOS_IVA)
    opcion = fn.submenu("TIPO DE IVA", *nombres, volver=False)
    return fn.TIPOS_IVA[nombres[opcion - 1]]

# Opción 1: calcula el ticket de una compra o separa el IVA de un precio.
def opcion_compras():
    opcion = fn.submenu("GESTIÓN DE COMPRAS", "Calcular ticket de compra", "Quitar el IVA a un precio")
    if opcion == 1:
        precios = fn.leer_lista("Precios de los artículos (separados por espacios): ", minimo=0)
        descuento = fn.leer_numero("Descuento en % (0 si no hay): ", minimo=0, maximo=100)
        iva = elegir_iva()
        subtotal, ahorro, importe_iva, total = fn.calcular_ticket(*precios, descuento=descuento, iva=iva)
        print(f"\n  Artículos: {len(precios)}")
        print(f"  Subtotal:  {subtotal:>9.2f} €")
        print(f"  Descuento: {-ahorro:>9.2f} €")
        print(f"  IVA {iva} %: {importe_iva:>9.2f} €")
        print(f"  TOTAL:     {total:>9.2f} €")
    elif opcion == 2:
        precio = fn.leer_numero("Precio con IVA incluido (€): ", minimo=0)
        iva = elegir_iva()
        base, impuesto = fn.quitar_iva(precio, iva)
        print(f"  Base: {base:.2f} € + IVA: {impuesto:.2f} €")

# Pide categorías de gasto con su importe hasta que se deja el nombre vacío.
def pedir_gastos():
    gastos = {}
    print("Escribe cada categoría y su importe (deja la categoría vacía para terminar).")
    while True:
        categoria = fn.leer_texto("  Categoría: ", obligatorio=False).lower()
        if not categoria:
            return gastos
        importe = fn.leer_numero(f"  Importe de {categoria} (€): ", minimo=0)
        gastos[categoria] = gastos.get(categoria, 0) + importe

# Opción 2: control de presupuesto, reparto de cuentas y plan de ahorro.
def opcion_economia():
    opcion = fn.submenu("GESTIÓN ECONÓMICA", "Presupuesto y gastos", "Repartir una cuenta",
                        "Plan de ahorro")
    if opcion == 1:
        presupuesto = fn.leer_numero("Presupuesto del mes (€): ", minimo=0)
        gastos = pedir_gastos()
        total, saldo, mayor = fn.resumen_presupuesto(presupuesto, **gastos)
        print(f"\n  Gastado: {total:.2f} € de {presupuesto:.2f} €")
        if saldo >= 0:
            print(f"  Te sobran {saldo:.2f} €")
        else:
            print(f"  Te has pasado en {-saldo:.2f} €")
        if mayor:
            print(f"  Donde más gastas: {mayor}")
    elif opcion == 2:
        total = fn.leer_numero("Importe de la cuenta (€): ", minimo=0)
        personas = fn.leer_numero("Número de personas: ", entero=True, minimo=1)
        propina = fn.leer_numero("Propina en % (0 si no hay): ", minimo=0, maximo=100)
        por_persona, total_final = fn.dividir_cuenta(total, personas, propina)
        print(f"  Total con propina: {total_final:.2f} € -> cada persona paga {por_persona:.2f} €")
    elif opcion == 3:
        objetivo = fn.leer_numero("¿Cuánto quieres ahorrar? (€): ", minimo=1)
        mensual = fn.leer_numero("¿Cuánto puedes ahorrar al mes? (€): ", minimo=1)
        print(f"  Lo conseguirás en {fn.meses_para_ahorrar(objetivo, mensual)} meses.")

# Deja elegir una conversión de un diccionario de conversores, pide el valor y muestra el resultado.
def usar_conversor(titulo, conversores):
    nombres = list(conversores)
    opcion = fn.submenu(titulo, *nombres)
    if opcion == 0:
        return
    funcion, unidad, minimo = conversores[nombres[opcion - 1]]
    valor = fn.leer_numero("Valor a convertir: ", minimo=minimo)
    print(f"  Resultado: {funcion(valor):.2f} {unidad}")

# Opción 3: conversores de temperatura, distancia y tiempo.
def opcion_conversores():
    opcion = fn.submenu("CONVERSORES", "Temperaturas", "Distancias", "Tiempos")
    if opcion == 1:
        usar_conversor("TEMPERATURAS", fn.CONVERSORES_TEMPERATURA)
    elif opcion == 2:
        usar_conversor("DISTANCIAS", fn.CONVERSORES_DISTANCIA)
    elif opcion == 3:
        tipo = fn.submenu("TIEMPOS", "Minutos -> días, horas y minutos", "Horas, minutos y segundos -> segundos")
        if tipo == 1:
            minutos = fn.leer_numero("Minutos: ", entero=True, minimo=0)
            dias, horas, mins = fn.desglosar_minutos(minutos)
            print(f"  {minutos} minutos = {dias} días, {horas} h y {mins} min")
        elif tipo == 2:
            horas = fn.leer_numero("Horas: ", entero=True, minimo=0)
            minutos = fn.leer_numero("Minutos: ", entero=True, minimo=0, maximo=59)
            segundos = fn.leer_numero("Segundos: ", entero=True, minimo=0, maximo=59)
            print(f"  Total: {fn.a_segundos(horas, minutos, segundos)} segundos")

# Muestra por pantalla una lista de contactos (pares nombre, datos).
def mostrar_contactos(contactos):
    if not contactos:
        print("  No hay contactos que mostrar.")
    for nombre, datos in contactos:
        extras = ", ".join(f"{clave}: {valor}" for clave, valor in datos.items() if clave != "telefono")
        print(f"  {nombre:<15} {datos['telefono']}   {extras}")

# Opción 4: ver, ordenar, buscar y añadir contactos de la agenda.
def opcion_agenda(agenda):
    opcion = fn.submenu("AGENDA DE CONTACTOS", "Ver de la A a la Z", "Ver de la Z a la A",
                        "Ordenar por ciudad", "Buscar contacto", "Añadir contacto")
    if opcion == 1:
        mostrar_contactos(fn.ordenar_contactos(agenda))
    elif opcion == 2:
        mostrar_contactos(fn.ordenar_contactos(agenda, inverso=True))
    elif opcion == 3:
        mostrar_contactos(fn.ordenar_contactos(agenda, campo="ciudad"))
    elif opcion == 4:
        texto = fn.leer_texto("Nombre o teléfono a buscar: ")
        mostrar_contactos(fn.buscar_contactos(agenda, texto).items())
    elif opcion == 5:
        nombre = fn.leer_texto("Nombre: ").title()
        telefono = fn.leer_texto("Teléfono (9 cifras): ")
        while not fn.telefono_valido(telefono):
            telefono = fn.leer_texto("  [!] Teléfono no válido, escribe 9 cifras: ")
        extras = {}
        ciudad = fn.leer_texto("Ciudad (opcional): ", obligatorio=False)
        email = fn.leer_texto("Email (opcional): ", obligatorio=False)
        if ciudad:
            extras["ciudad"] = ciudad
        if email:
            extras["email"] = email
        if fn.anadir_contacto(agenda, nombre, telefono, **extras):
            print("  Contacto guardado.")
        else:
            print("  Ya existe un contacto con ese nombre.")

# Muestra por pantalla una lista de productos en forma de tabla.
def mostrar_productos(productos):
    if not productos:
        print("  No hay productos que mostrar.")
    for p in productos:
        print(f"  {p['codigo']:<5} {p['nombre']:<20} {p['precio']:>7.2f} €   stock: {p['stock']}")

# Opción 5: inventario, búsqueda, registro, ventas, reposición y control de stock.
def opcion_productos(inventario):
    opcion = fn.submenu("GESTIÓN DE PRODUCTOS", "Ver inventario", "Buscar producto",
                        "Registrar producto", "Vender unidades", "Reponer unidades",
                        "Productos con poco stock")
    if opcion == 1:
        mostrar_productos(inventario)
        print(f"  Valor total del almacén: {fn.valor_inventario(inventario):.2f} €")
    elif opcion == 2:
        mostrar_productos(fn.buscar_productos(inventario, fn.leer_texto("Código o nombre: ")))
    elif opcion == 3:
        codigo = fn.leer_texto("Código nuevo: ").upper()
        if fn.producto_por_codigo(inventario, codigo):
            print("  Ese código ya está en uso.")
            return
        nombre = fn.leer_texto("Nombre: ")
        precio = fn.leer_numero("Precio (€): ", minimo=0)
        stock = fn.leer_numero("Unidades iniciales: ", entero=True, minimo=0)
        fn.registrar_producto(inventario, codigo, nombre, precio, stock)
        print("  Producto registrado.")
    elif opcion in (4, 5):
        codigo = fn.leer_texto("Código del producto: ")
        unidades = fn.leer_numero("Unidades: ", entero=True, minimo=1)
        cantidad = -unidades if opcion == 4 else unidades
        _, mensaje = fn.cambiar_stock(inventario, codigo, cantidad)
        print(" ", mensaje)
    elif opcion == 6:
        minimo = fn.leer_numero("Avisar por debajo de cuántas unidades: ", entero=True, minimo=1)
        mostrar_productos(fn.stock_bajo(inventario, minimo))

# Opción 6: factorial, Fibonacci y máximo común divisor.
def opcion_matematicas():
    opcion = fn.submenu("UTILIDADES MATEMÁTICAS", "Factorial", "Sucesión de Fibonacci",
                        "Máximo común divisor")
    if opcion == 1:
        n = fn.leer_numero("Número (0-300): ", entero=True, minimo=0, maximo=300)
        print(f"  {n}! = {fn.factorial(n)}")
    elif opcion == 2:
        n = fn.leer_numero("¿Cuántos términos quieres? (1-50): ", entero=True, minimo=1, maximo=50)
        print("  ", [fn.fibonacci(i) for i in range(n)])
    elif opcion == 3:
        a = fn.leer_numero("Primer número: ", entero=True, minimo=1)
        b = fn.leer_numero("Segundo número: ", entero=True, minimo=1)
        print(f"  MCD({a}, {b}) = {fn.mcd(a, b)}")

# Opción 7: estadísticas de una lista de números y filtrado según una condición.
def opcion_analisis():
    numeros = fn.leer_lista("Escribe los números separados por espacios: ")
    minimo, maximo, media, mediana = fn.estadisticas(numeros)
    print(f"\n  Cantidad: {len(numeros)}  Mínimo: {minimo}  Máximo: {maximo}")
    print(f"  Media: {media}  Mediana: {mediana}")
    print(f"  Ordenados: {sorted(numeros)}")

    nombres = list(fn.FILTROS)
    opcion = fn.submenu("FILTRAR LA LISTA", *nombres)
    if opcion == 0:
        return
    condicion, necesita_valor = fn.FILTROS[nombres[opcion - 1]]
    referencia = fn.leer_numero("Valor de referencia: ") if necesita_valor else 0
    resultado = fn.filtrar(numeros, condicion, referencia)
    print(f"  Resultado: {resultado if resultado else 'ningún número cumple la condición'}")

# Bucle principal: muestra el menú y ejecuta la opción elegida hasta que se elige salir.
def main():
    agenda = fn.agenda_inicial()
    inventario = fn.inventario_inicial()
    while True:
        fn.mostrar_menu_principal()
        opcion = fn.leer_numero("Elige una opción (1-8): ", entero=True, minimo=1, maximo=8)
        if opcion == 1:
            opcion_compras()
        elif opcion == 2:
            opcion_economia()
        elif opcion == 3:
            opcion_conversores()
        elif opcion == 4:
            opcion_agenda(agenda)
        elif opcion == 5:
            opcion_productos(inventario)
        elif opcion == 6:
            opcion_matematicas()
        elif opcion == 7:
            opcion_analisis()
        elif fn.confirmar("¿Seguro que quieres salir? (s/n): "):
            print("¡Hasta la próxima!")
            break

if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nPrograma cerrado.")