from global_utils import print_number_exercise
from menu_utils import mostrar_menu, solicitar_coordenadas
from point_operations import ejecutar_opcion


def main():
    print_number_exercise(2)

    punto1 = solicitar_coordenadas(1)
    punto2 = solicitar_coordenadas(2)

    continuar = True
    while continuar:
        mostrar_menu()
        opcion = input("\nSelecciona una opción: ")
        continuar = ejecutar_opcion(opcion, punto1, punto2)


if __name__ == "__main__":
    main()
