import math


class Forme:
    """Classe de base : longueur = côté du polygone ou rayon du cercle."""

    def __init__(self, longueur):
        self.longueur = longueur

    def aire(self):
        pass

    def perimetre(self):
        pass


class Cercle(Forme):
    def perimetre(self):
        return 2 * math.pi * self.longueur

    def aire(self):
        return math.pi * self.longueur ** 2


class Triangle(Forme):
    def perimetre(self):
        return 3 * self.longueur

    def aire(self):
        return (math.sqrt(3) / 4) * self.longueur ** 2


class Rectangle(Forme):
    def perimetre(self):
        return 4 * self.longueur

    def aire(self):
        return self.longueur ** 2


class Pentagone(Forme):
    def perimetre(self):
        return 5 * self.longueur

    def aire(self):
        c = self.longueur
        return (5 * c ** 2) / (4 * math.tan(math.pi / 5))


class Hexagone(Forme):
    def perimetre(self):
        return 6 * self.longueur

    def aire(self):
        return (3 * math.sqrt(3) / 2) * self.longueur ** 2


class Heptagone(Forme):
    def perimetre(self):
        return 7 * self.longueur

    def aire(self):
        c = self.longueur
        return (7 * c ** 2) / (4 * math.tan(math.pi / 7))


class Octogone(Forme):
    def perimetre(self):
        return 8 * self.longueur

    def aire(self):
        return 2 * (1 + math.sqrt(2)) * self.longueur ** 2


formes = [
    Cercle(5),
    Triangle(5),
    Rectangle(5),
    Pentagone(5),
    Hexagone(5),
    Heptagone(5),
    Octogone(5),
]

for forme in formes:
    print(f"{type(forme).__name__} : périmètre = {forme.perimetre():.2f}, aire = {forme.aire():.2f}")