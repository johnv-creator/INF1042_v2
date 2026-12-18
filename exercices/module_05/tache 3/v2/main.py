import pygame
from settings import LARGEUR, HAUTEUR, FPS, NOIR, BLANC, GRIS, JAUNE
from player import Player


def main():
    pygame.init()
    ecran = pygame.display.set_mode((LARGEUR, HAUTEUR))
    pygame.display.set_caption("Mon jeu - Version 2")
    clock = pygame.time.Clock()
    police = pygame.font.SysFont(None, 36)

    joueur = Player(100, HAUTEUR // 2)

    obstacles = [
        pygame.Rect(300, 100, 40, 250),
        pygame.Rect(500, 300, 40, 250),
        pygame.Rect(150, 450, 250, 40),
    ]

    pieces = [
        pygame.Rect(200, 150, 20, 20),
        pygame.Rect(420, 200, 20, 20),
        pygame.Rect(650, 120, 20, 20),
        pygame.Rect(650, 480, 20, 20),
        pygame.Rect(120, 520, 20, 20),
    ]
    score = 0

    running = True
    while running:
        dt = clock.tick(FPS) / 1000

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        joueur.update(dt, obstacles)

        for piece in pieces[:]:
            if joueur.rect.colliderect(piece):
                pieces.remove(piece)
                score += 1

        ecran.fill(NOIR)
        for obstacle in obstacles:
            pygame.draw.rect(ecran, GRIS, obstacle)
        for piece in pieces:
            pygame.draw.rect(ecran, JAUNE, piece)
        joueur.draw(ecran)

        texte = police.render(f"Score : {score}", True, BLANC)
        ecran.blit(texte, (10, 10))
        if not pieces:
            gagne = police.render("Bravo, toutes les pièces collectées !", True, BLANC)
            ecran.blit(gagne, (LARGEUR // 2 - 220, HAUTEUR // 2))

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()