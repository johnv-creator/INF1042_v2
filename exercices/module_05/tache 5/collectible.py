import pygame
from settings import JAUNE


class Piece(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((20, 20))
        self.image.fill(JAUNE)
        self.rect = self.image.get_rect(topleft=(x, y))