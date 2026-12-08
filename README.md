# UD02 · Mi Asistente Personal en Python

Proyecto de la unidad 2 (Funciones) de Programación IA. Autor: Jesús Benítez Pitt.

## Contenido

### Archivos de práctica

Cada archivo trabaja un tipo de función y se puede ejecutar por separado. Al final de cada uno hay pruebas con datos de ejemplo.

| Archivo | Qué practica | Ejemplos |
|---|---|---|
| `AP_SinParametros.py` | Funciones sin parámetros | bienvenida, hora, día de la semana, consejo aleatorio |
| `AP_UnParametro.py` | Funciones con un parámetro | Celsius a Kelvin, número primo, contar palabras, letra del DNI |
| `AP_VariosParametros.py` | Varios parámetros, parámetros opcionales, `*args`, `**kwargs` y varios valores de retorno | IMC, interés compuesto, ticket, ficha de mascota, tiempo de viaje |
| `AP_ListasDiccionarios.py` | Funciones con listas y diccionarios | lista de la compra, frecuencia de palabras, carrito, temperaturas |
| `AP_Recursividad.py` | Funciones recursivas, cada una con su caso base | suma de una lista, invertir texto, palíndromos, decimal a binario |
| `APLambda.py` | Funciones lambda con `map`, `filter`, `sorted` y `reduce` | IVA, notas aprobadas, ordenar productos |

### Proyecto `Proyecto_AsistentePersonal/`

- `funciones.py`: contiene solo la lógica. Las funciones reciben datos y devuelven resultados, y también incluye las funciones que piden y validan datos.
- `main.py`: contiene el menú interactivo. Pide los datos y llama a las funciones de `funciones.py`.

Opciones del menú:

1. **Gestión de compras**: ticket con descuento e IVA, y quitar el IVA a un precio.
2. **Gestión económica**: presupuesto por categorías, reparto de una cuenta con propina y plan de ahorro.
3. **Conversores**: temperaturas, distancias y tiempos.
4. **Agenda de contactos**: ordenar por nombre o ciudad, buscar y añadir contactos.
5. **Gestión de productos**: inventario, búsqueda, registro, ventas, reposición y aviso de poco stock.
6. **Utilidades matemáticas**: factorial, Fibonacci y MCD, todas recursivas.
7. **Análisis de información**: mínimo, máximo, media y mediana, y filtrado de la lista.
8. **Salir**

## Cómo se ejecuta

Archivos de práctica:

```
python AP_Recursividad.py
```

Proyecto:

```
cd Proyecto_AsistentePersonal
python main.py
```
