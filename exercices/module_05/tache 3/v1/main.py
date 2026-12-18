import pygame
from settings import LARGEUR, HAUTEUR, FPS, NOIR
from player import Player


def main():
    pygame.init()
    ecran = pygame.display.set_mode((LARGEUR, HAUTEUR))
    pygame.display.set_caption("Mon jeu - Version 1")
    clock = pygame.time.Clock()

    joueur = Player(LARGEUR // 2, HAUTEUR // 2)

    running = True
    while running:
        dt = clock.tick(FPS) / 1000

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        joueur.update(dt)

        ecran.fill(NOIR)
        joueur.draw(ecran)
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()