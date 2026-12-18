import pygame
from settings import LARGEUR, GRIS, FPS, BLANC, HAUTEUR, SOL_Y, NOIR
from player import Player
from sprites import Projectile, Ennemi, Piece


def main():
    pygame.init()
    ecran = pygame.display.set_mode((LARGEUR, HAUTEUR))
    pygame.display.set_caption("Mon jeu - Version 3")
    clock = pygame.time.Clock()
    police = pygame.font.SysFont(None, 36)

    joueur = Player(100, SOL_Y - 40)
    projectiles = pygame.sprite.Group()
    ennemis = pygame.sprite.Group(
        Ennemi(350, SOL_Y - 36, 300, 550),
        Ennemi(650, SOL_Y - 36, 600, 780),
    )
    pieces = pygame.sprite.Group(
        Piece(220, SOL_Y - 90), Piece(450, SOL_Y - 140),
        Piece(620, SOL_Y - 90), Piece(730, SOL_Y - 160),
    )
    score = 0
    direction = 1
    delai_tir = 0

    running = True
    while running:
        dt = clock.tick(FPS) / 1000

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_LEFT, pygame.K_a):
                    direction = -1
                if event.key in (pygame.K_RIGHT, pygame.K_d):
                    direction = 1
                if event.key == pygame.K_f and delai_tir <= 0:
                    projectiles.add(Projectile(joueur.rect.centerx, joueur.rect.centery, direction))
                    delai_tir = 0.3
        if delai_tir > 0:
            delai_tir -= dt

        joueur.update(dt)
        projectiles.update(dt)
        ennemis.update(dt)

        pygame.sprite.groupcollide(projectiles, ennemis, True, True)

        if pygame.sprite.spritecollide(joueur, ennemis, False):
            joueur.toucher()

        ramassees = pygame.sprite.spritecollide(joueur, pieces, True)
        score += len(ramassees)

        ecran.fill(NOIR)
        pygame.draw.rect(ecran, GRIS, (0, SOL_Y, LARGEUR, HAUTEUR - SOL_Y))
        pieces.draw(ecran)
        ennemis.draw(ecran)
        projectiles.draw(ecran)
        joueur.draw(ecran)

        ecran.blit(police.render(f"Score : {score}   Vies : {joueur.vies}", True, BLANC), (10, 10))
        ecran.blit(police.render("Flèches/WASD bouger, Espace sauter, F tirer", True, BLANC), (10, 45))
        if joueur.vies <= 0:
            ecran.blit(police.render("Partie terminée !", True, BLANC), (LARGEUR // 2 - 110, HAUTEUR // 2))
        elif not pieces and not ennemis:
            ecran.blit(police.render("Bravo, tu as gagné !", True, BLANC), (LARGEUR // 2 - 130, HAUTEUR // 2))

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()