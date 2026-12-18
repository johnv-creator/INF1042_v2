import pygame
from settings import LARGEUR, BLEU, TAILLE_JOUEUR, VITESSE_JOUEUR, GRAVITY, FORCE_SAUT, SOL_Y


class Player(pygame.sprite.Sprite):
    def __init__(self, x: object, y: object) -> None:
        super().__init__()
        self.image = pygame.Surface((TAILLE_JOUEUR, TAILLE_JOUEUR))
        self.image.fill(BLEU)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.velocity_y = 0
        self.au_sol = False
        self.vies = 3
        self.invincible = 0

    def update(self, dt):
        touches = pygame.key.get_pressed()
        dx = 0
        if touches[pygame.K_LEFT] or touches[pygame.K_a]:
            dx -= 1
        if touches[pygame.K_RIGHT] or touches[pygame.K_d]:
            dx += 1
        self.rect.x += dx * VITESSE_JOUEUR * dt
        self.rect.x = max(0, min(self.rect.x, LARGEUR - TAILLE_JOUEUR))

        if (touches[pygame.K_SPACE] or touches[pygame.K_UP] or touches[pygame.K_w]) and self.au_sol:
            self.velocity_y = FORCE_SAUT
            self.au_sol = False
        self.velocity_y += GRAVITY * dt
        self.rect.y += self.velocity_y * dt
        if self.rect.bottom >= SOL_Y:
            self.rect.bottom = SOL_Y
            self.velocity_y = 0
            self.au_sol = True

        if self.invincible > 0:
            self.invincible -= dt

    def toucher(self):
        if self.invincible <= 0:
            self.vies -= 1
            self.invincible = 1.5
            return True
        return False

    def draw(self, ecran):
        if self.invincible > 0 and int(self.invincible * 10) % 2 == 0:
            return
        ecran.blit(self.image, self.rect)