from point_class import Punto


def mostrar_menu():
    print("\n" + "="*50)
    print("MENÚ DE OPCIONES")
    print("="*50)
    print("1. Mostrar a qué cuadrante pertenece cada punto")
    print("2. Calcular el vector entre los puntos")
    print("3. Calcular la distancia entre los puntos")
    print("4. Mostrar información de los puntos")
    print("5. Mostrar resumen completo (todos los datos)")
    print("0. Salir del programa")
    print("="*50)


def solicitar_coordenadas(numero_punto):
    punto_texto = "PRIMER" if numero_punto == 1 else "SEGUNDO"
    print(f"\nIngresa las coordenadas del {punto_texto} punto:")

    try:
        x = float(input("Coordenada X: "))
        y = float(input("Coordenada Y: "))
    except ValueError:
        print("Error: Debes ingresar números válidos")
        exit(1)

    punto = Punto(x, y)
    print(f"✓ {punto_texto.capitalize()} punto guardado: {punto}")
    return punto
