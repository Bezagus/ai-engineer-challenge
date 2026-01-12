from global_utils import print_number_exercise
from menu_utils import show_menu, request_coordinates
from point_operations import execute_option


def main():
    print_number_exercise(2)

    point1 = request_coordinates(1)
    point2 = request_coordinates(2)

    continue_loop = True
    while continue_loop:
        show_menu()
        option = input("\nSelecciona una opción: ")
        continue_loop = execute_option(option, point1, point2)


if __name__ == "__main__":
    main()
