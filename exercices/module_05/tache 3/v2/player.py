import pygame
from settings import LARGEUR, HAUTEUR, BLEU, TAILLE_JOUEUR, VITESSE_JOUEUR


class Player:
    def __init__(self, x, y):
        self.rect = pygame.Rect(x, y, TAILLE_JOUEUR, TAILLE_JOUEUR)
        self.vitesse = VITESSE_JOUEUR

    def update(self, dt, obstacles=None):
        touches = pygame.key.get_pressed()
        dx = 0
        dy = 0
        if touches[pygame.K_LEFT] or touches[pygame.K_a]:
            dx -= 1
        if touches[pygame.K_RIGHT] or touches[pygame.K_d]:
            dx += 1
        if touches[pygame.K_UP] or touches[pygame.K_w]:
            dy -= 1
        if touches[pygame.K_DOWN] or touches[pygame.K_s]:
            dy += 1

        self.rect.x += dx * self.vitesse * dt
        if obstacles:
            for obstacle in obstacles:
                if self.rect.colliderect(obstacle):
                    if dx > 0:
                        self.rect.right = obstacle.left
                    elif dx < 0:
                        self.rect.left = obstacle.right

        self.rect.y += dy * self.vitesse * dt
        if obstacles:
            for obstacle in obstacles:
                if self.rect.colliderect(obstacle):
                    if dy > 0:
                        self.rect.bottom = obstacle.top
                    elif dy < 0:
                        self.rect.top = obstacle.bottom

        self.rect.clamp_ip(pygame.Rect(0, 0, LARGEUR, HAUTEUR))

    def draw(self, ecran):
        pygame.draw.rect(ecran, BLEU, self.rect)