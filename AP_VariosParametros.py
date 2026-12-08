# Calcula el índice de masa corporal a partir del peso (kg) y la altura (m).
def calcular_imc(peso, altura):
    return round(peso / altura ** 2, 1)

# Calcula el dinero final de un ahorro con interés compuesto.
# La tasa (en %) y los años son opcionales: si no se indican valen 3 % y 1 año.
def calcular_ahorro(capital, tasa=3, anos=1):
    return round(capital * (1 + tasa / 100) ** anos, 2)

# Recibe cualquier cantidad de precios (*args) y devuelve el total del ticket.
def total_ticket(*precios):
    return round(sum(precios), 2)

# Recibe el nombre de una mascota y cualquier número de datos con nombre (**kwargs)
# y devuelve una ficha de texto con todos ellos.
def ficha_mascota(nombre, **datos):
    lineas = [f"Mascota: {nombre}"]
    for clave, valor in datos.items():
        lineas.append(f"  - {clave}: {valor}")
    return "\n".join(lineas)

# Calcula cuánto se tarda en recorrer una distancia (km) a una velocidad (km/h).
# Devuelve dos resultados: horas y minutos. Si la velocidad no es válida devuelve (0, 0).
def tiempo_viaje(distancia, velocidad):
    if velocidad <= 0:
        return 0, 0
    minutos_totales = round(distancia / velocidad * 60)
    return minutos_totales // 60, minutos_totales % 60

if __name__ == "__main__":
    print("IMC de 70 kg y 1,75 m:", calcular_imc(70, 1.75))
    print("1000 € con valores por defecto:", calcular_ahorro(1000))
    print("1000 € al 5 % durante 10 años:", calcular_ahorro(1000, 5, 10))
    print("1000 € a 4 años (tasa por defecto):", calcular_ahorro(1000, anos=4))
    print("Ticket de 3 artículos:", total_ticket(2.50, 1.25, 3.99))
    print("Ticket vacío:", total_ticket())
    print(ficha_mascota("Toby", especie="perro", edad=4, color="marrón"))
    print(ficha_mascota("Nube"))
    horas, minutos = tiempo_viaje(250, 100)
    print(f"250 km a 100 km/h: {horas} h {minutos} min")
    print("Velocidad 0:", tiempo_viaje(250, 0))