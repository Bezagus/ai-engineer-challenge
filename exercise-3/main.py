from global_utils import print_number_exercise, separator
from game import minion_game
from show_instructions import show_instructions
from request_string import request_string

def main():
    print_number_exercise(3)
    show_instructions()

    game_string = request_string()
    minion_game(game_string)

    print(separator)
    print("¡Gracias por jugar!")
    print(separator)


if __name__ == '__main__':
    main()
