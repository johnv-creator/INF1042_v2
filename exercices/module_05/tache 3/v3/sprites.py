import pygame
from settings import LARGEUR, ROUGE, JAUNE, BLANC


class Projectile(pygame.sprite.Sprite):
    def __init__(self, x, y, direction=1):
        super().__init__()
        self.image = pygame.Surface((12, 6))
        self.image.fill(BLANC)
        self.rect = self.image.get_rect(center=(x, y))
        self.vitesse = 600 * direction

    def update(self, dt):
        self.rect.x += self.vitesse * dt
        if self.rect.right < 0 or self.rect.left > LARGEUR:
            self.kill()


class Ennemi(pygame.sprite.Sprite):
    def __init__(self, x, y, borne_gauche, borne_droite):
        super().__init__()
        self.image = pygame.Surface((36, 36))
        self.image.fill(ROUGE)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.borne_gauche = borne_gauche
        self.borne_droite = borne_droite
        self.vitesse = 120

    def update(self, dt):
        self.rect.x += self.vitesse * dt
        if self.rect.left <= self.borne_gauche or self.rect.right >= self.borne_droite:
            self.vitesse = -self.vitesse


class Piece(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((20, 20))
        self.image.fill(JAUNE)
        self.rect = self.image.get_rect(topleft=(x, y))