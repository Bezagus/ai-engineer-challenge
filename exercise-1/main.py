from utils import distancia, calcular_base, calcular_altura, calcular_area
from global_utils import separator, print_number_exercise


def main():
    print_number_exercise(1)

    print("\nIngrese las coordenadas de los dos puntos que forman la diagonal del rectángulo:")
    print("\nPunto 1 (esquina de la diagonal):")
    x1 = float(input("  Ingrese la coordenada x1: "))
    y1 = float(input("  Ingrese la coordenada y1: "))

    print("\nPunto 2 (esquina opuesta de la diagonal):")
    x2 = float(input("  Ingrese la coordenada x2: "))
    y2 = float(input("  Ingrese la coordenada y2: "))

    print(f"\nPunto 1: ({x1}, {y1})")
    print(f"Punto 2: ({x2}, {y2})")
    print("\n" + separator)

    print("\n1. DISTANCIA (DIAGONAL):")
    dist = distancia(x1, y1, x2, y2)

    print("\n2. BASE:")
    base = calcular_base(x1, x2)

    print("\n3. ALTURA:")
    altura = calcular_altura(y1, y2)

    print("\n4. ÁREA:")
    area = calcular_area(base, altura)

    print("\n" + separator)
    print("RESUMEN:")
    print(separator)
    print(f"Diagonal: {dist:.2f}")
    print(f"Base: {base:.2f}")
    print(f"Altura: {altura:.2f}")
    print(f"Área: {area:.2f}")
    print(separator)


if __name__ == "__main__":
    main()
