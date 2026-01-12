def minion_game(string):
    vowels = 'AEIOU'
    kevin_score = 0
    stuart_score = 0
    string_length = len(string)

    print(f"\nAnalizando el string: '{string}'")
    print(f"Longitud: {string_length} caracteres\n")

    for i in range(string_length):
        substrings_count = string_length - i

        if string[i] in vowels:
            kevin_score += substrings_count
        else:
            stuart_score += substrings_count

    print("RESULTADOS:")
    print(f"Kevin (vocales):     {kevin_score} puntos")
    print(f"Stuart (consonantes): {stuart_score} puntos")
    print()
    print("GANADOR: ", end="")

    if kevin_score > stuart_score:
        print(f"Kevin {kevin_score}")
    elif stuart_score > kevin_score:
        print(f"Stuart {stuart_score}")
    else:
        print("Empate")