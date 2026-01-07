import math


def distancia(x1, y1, x2, y2):
    dist = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
    print(f"La distancia entre los puntos ({x1}, {y1}) y ({x2}, {y2}) es: {dist:.2f}")
    return dist


def calcular_base(x1, x2):
    base = abs(x2 - x1)
    print(f"La base del rectángulo es: {base:.2f}")
    return base


def calcular_altura(y1, y2):
    altura = abs(y2 - y1)
    print(f"La altura del rectángulo es: {altura:.2f}")
    return altura


def calcular_area(base, altura):
    area = base * altura
    print(f"El área del rectángulo es: {area:.2f}")
    return area
