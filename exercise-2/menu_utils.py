from point_class import Point
from global_utils import separator


def show_menu():
    print(separator)
    print("MENÚ DE OPCIONES")
    print(separator)
    print("1. Mostrar a qué cuadrante pertenece cada punto")
    print("2. Calcular el vector entre los puntos")
    print("3. Calcular la distancia entre los puntos")
    print("4. Mostrar información de los puntos")
    print("5. Mostrar resumen completo (todos los datos)")
    print("0. Salir del programa")
    print(separator)


def request_coordinates(point_number):
    point_text = "PRIMER" if point_number == 1 else "SEGUNDO"
    print(f"\nIngresa las coordenadas del {point_text} punto:")

    try:
        x = float(input("Coordenada X: "))
        y = float(input("Coordenada Y: "))
    except ValueError:
        print("Error: Debes ingresar números válidos")
        exit(1)

    point = Point(x, y)
    print(f"✓ {point_text.capitalize()} punto guardado: {point}")
    return point
