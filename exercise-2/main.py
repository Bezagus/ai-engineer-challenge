"""
Programa principal para trabajar con puntos en el plano cartesiano
Permite calcular cuadrantes, vectores y distancias entre dos puntos
"""
from global_utils import print_number_exercise
from menu_utils import mostrar_menu, solicitar_coordenadas
from point_operations import ejecutar_opcion


def main():
    """Función principal del programa"""
    print_number_exercise(2)

    # Solicitar los dos puntos al usuario
    punto1 = solicitar_coordenadas(1)
    punto2 = solicitar_coordenadas(2)

    # Menú interactivo
    continuar = True
    while continuar:
        mostrar_menu()
        opcion = input("\nSelecciona una opción: ")
        continuar = ejecutar_opcion(opcion, punto1, punto2)


if __name__ == "__main__":
    main()
