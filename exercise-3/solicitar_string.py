def solicitar_string():
    while True:
        print("\nIngresa el string para jugar:")
        print("(Solo letras MAYÚSCULAS, sin espacios)")
        s = input("→ ").strip()

        if not s:
            print("El string no puede estar vacío. Intenta de nuevo.")
            continue

        if not s.isupper():
            print("El string debe contener solo MAYÚSCULAS. Intenta de nuevo.")
            continue

        if not s.isalpha():
            print("El string debe contener solo letras. Intenta de nuevo.")
            continue

        return s