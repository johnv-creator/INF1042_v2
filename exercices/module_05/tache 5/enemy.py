import pygame
from settings import ROUGE


class Ennemi(pygame.sprite.Sprite):
    def __init__(self, x, y, borne_gauche, borne_droite, vitesse=120):
        super().__init__()
        self.image = pygame.Surface((36, 36))
        self.image.fill(ROUGE)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.borne_gauche = borne_gauche
        self.borne_droite = borne_droite
        self.vitesse = vitesse

    def update(self, dt):
        self.rect.x += self.vitesse * dt
        if self.rect.left <= self.borne_gauche or self.rect.right >= self.borne_droite:
            self.vitesse = -self.vitesse