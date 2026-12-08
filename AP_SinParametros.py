import random
from datetime import datetime

# Muestra por pantalla un mensaje de bienvenida enmarcado.
def mostrar_bienvenida():
    print("=" * 40)
    print("   Bienvenido a tu asistente en Python")
    print("=" * 40)

# Devuelve la hora actual del sistema en formato HH:MM.
def hora_actual():
    return datetime.now().strftime("%H:%M")

# Devuelve el nombre del día de la semana en el que estamos.
def dia_semana():
    dias = ["lunes", "martes", "miércoles", "jueves", "viernes", "sábado", "domingo"]
    return dias[datetime.now().weekday()]

# Elige al azar un consejo de estudio de una lista y lo devuelve.
def consejo_del_dia():
    consejos = [
        "Bebe agua mientras estudias.",
        "Haz una pausa de 5 minutos cada 50 de trabajo.",
        "Repasa lo de ayer antes de empezar algo nuevo.",
        "Sube tus cambios a GitHub al terminar el día.",
    ]
    return random.choice(consejos)

# Genera y devuelve un código numérico aleatorio de 4 cifras.
def codigo_aleatorio():
    return random.randint(1000, 9999)

if __name__ == "__main__":
    mostrar_bienvenida()
    print("Son las", hora_actual(), "del", dia_semana())
    print("Consejo:", consejo_del_dia())
    print("Código de verificación:", codigo_aleatorio())