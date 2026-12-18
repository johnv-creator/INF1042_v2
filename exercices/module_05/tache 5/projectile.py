import pygame
from settings import LARGEUR, BLANC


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