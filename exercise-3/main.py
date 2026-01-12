from global_utils import print_number_exercise
from game import minion_game
from mostrar_instrucciones import mostrar_instrucciones
from solicitar_string import solicitar_string

def main():
    print_number_exercise(3)
    mostrar_instrucciones()

    string_juego = solicitar_string()
    minion_game(string_juego)

    print("\n" + "=" * 50)
    print("¡Gracias por jugar!")
    print("=" * 50)


if __name__ == '__main__':
    main()
