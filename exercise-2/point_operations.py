import math


def mostrar_cuadrantes(punto1, punto2):
    print("\n--- CUADRANTES ---")
    print(f"Punto 1 {punto1}: {punto1.cuadrante()}")
    print(f"Punto 2 {punto2}: {punto2.cuadrante()}")


def mostrar_vector(punto1, punto2):
    print("\n--- VECTOR ---")
    vector = punto1.vector(punto2.x, punto2.y)
    print(f"Vector desde {punto1} hasta {punto2}: {vector}")


def mostrar_distancia(punto1, punto2):
    print("\n--- DISTANCIA ---")
    punto1.distancia(punto2.x, punto2.y)


def mostrar_informacion_puntos(punto1, punto2):
    print("\n--- INFORMACIÓN DE LOS PUNTOS ---")
    print(f"Punto 1: {punto1}")
    print(f"Punto 2: {punto2}")


def mostrar_resumen_completo(punto1, punto2):
    print("\n" + "="*50)
    print("RESUMEN COMPLETO")
    print("="*50)

    print("\n- PUNTOS:")
    print(f"   Punto 1: {punto1}")
    print(f"   Punto 2: {punto2}")

    print("\n- CUADRANTES:")
    print(f"   Punto 1: {punto1.cuadrante()}")
    print(f"   Punto 2: {punto2.cuadrante()}")

    print("\n- VECTOR:")
    vector = punto1.vector(punto2.x, punto2.y)
    print(f"   Vector desde {punto1} hasta {punto2}: {vector}")

    print("\n- DISTANCIA:")
    dx = punto2.x - punto1.x
    dy = punto2.y - punto1.y
    distancia = math.sqrt(dx**2 + dy**2)
    print(f"   La distancia entre {punto1} y {punto2} es: {distancia:.2f}")

    print("\n" + "="*50)


def ejecutar_opcion(opcion, punto1, punto2):
    if opcion == "1":
        mostrar_cuadrantes(punto1, punto2)
    elif opcion == "2":
        mostrar_vector(punto1, punto2)
    elif opcion == "3":
        mostrar_distancia(punto1, punto2)
    elif opcion == "4":
        mostrar_informacion_puntos(punto1, punto2)
    elif opcion == "5":
        mostrar_resumen_completo(punto1, punto2)
    elif opcion == "0":
        print("\n¡Hasta luego! Saliendo del programa...")
        return False
    else:
        print("\nOpción no válida. Por favor, selecciona una opción del menú.")

    return True
