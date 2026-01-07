import math

class Punto:
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y

    def __str__(self):
        return f"({self.x},{self.y})"

    def cuadrante(self):
        if self.x == 0 and self.y == 0:
            return "El punto está en el origen"
        elif self.x == 0:
            return "El punto está sobre el eje Y"
        elif self.y == 0:
            return "El punto está sobre el eje X"
        elif self.x > 0 and self.y > 0:
            return "Cuadrante I"
        elif self.x < 0 < self.y:
            return "Cuadrante II"
        elif self.x < 0 and self.y < 0:
            return "Cuadrante III"
        else:
            return "Cuadrante IV"

    def vector(self, otro_x, otro_y):
        dx = otro_x - self.x
        dy = otro_y - self.y
        return (dx, dy)

    def distancia(self, otro_x, otro_y):
        dx = otro_x - self.x
        dy = otro_y - self.y
        dist = math.sqrt(dx**2 + dy**2)
        print(f"La distancia entre {self} y ({otro_x},{otro_y}) es: {dist:.2f}")
        return dist