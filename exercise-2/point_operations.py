import math
from global_utils import separator


def show_quadrants(point1, point2):
    print("\n--- CUADRANTES ---")
    print(f"Punto 1 {point1}: {point1.quadrant()}")
    print(f"Punto 2 {point2}: {point2.quadrant()}")


def show_vector(point1, point2):
    print("\n--- VECTOR ---")
    vector = point1.vector(point2.x, point2.y)
    print(f"Vector desde {point1} hasta {point2}: {vector}")


def show_distance(point1, point2):
    print("\n--- DISTANCIA ---")
    point1.distancia(point2.x, point2.y)


def show_point_information(point1, point2):
    print("\n--- INFORMACIÓN DE LOS PUNTOS ---")
    print(f"Punto 1: {point1}")
    print(f"Punto 2: {point2}")


def show_complete_summary(point1, point2):
    print(separator)
    print("RESUMEN COMPLETO")
    print(separator)

    print("\n-> PUNTOS:")
    print(f"Punto 1: {point1}")
    print(f"Punto 2: {point2}")

    print("\n-? CUADRANTES:")
    print(f"Punto 1: {point1.quadrant()}")
    print(f"Punto 2: {point2.quadrant()}")

    print("\n-> VECTOR:")
    vector = point1.vector(point2.x, point2.y)
    print(f"Vector desde {point1} hasta {point2}: {vector}")

    print("\n-> DISTANCIA:")
    dx = point2.x - point1.x
    dy = point2.y - point1.y
    distance = math.sqrt(dx**2 + dy**2)
    print(f"La distancia entre {point1} y {point2} es: {distance:.2f}")

    print(separator)


def execute_option(option, point1, point2):
    if option == "1":
        show_quadrants(point1, point2)
    elif option == "2":
        show_vector(point1, point2)
    elif option == "3":
        show_distance(point1, point2)
    elif option == "4":
        show_point_information(point1, point2)
    elif option == "5":
        show_complete_summary(point1, point2)
    elif option == "0":
        print("\nChau! Saliendo del programa...")
        return False
    else:
        print("\nOpción no válida. Por favor, selecciona una opción del menú.")

    return True
