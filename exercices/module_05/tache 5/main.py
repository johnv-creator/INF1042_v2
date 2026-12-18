import pygame
from settings import LARGEUR, HAUTEUR, FPS, NOIR, BLANC, GRIS, SOL_Y
from player import Player
from projectile import Projectile
from level import creer_niveau


def main():
    pygame.init()
    ecran = pygame.display.set_mode((LARGEUR, HAUTEUR))
    pygame.display.set_caption("Projet final - Mon jeu 2D")
    clock = pygame.time.Clock()
    police = pygame.font.SysFont(None, 36)
    grande = pygame.font.SysFont(None, 56)

    etat = "demarrage"
    niveau = 1
    score = 0
    joueur = Player(100, SOL_Y - 40)
    projectiles = pygame.sprite.Group()
    ennemis, pieces = creer_niveau(niveau)
    direction = 1
    delai_tir = 0

    def recommencer():
        nonlocal niveau, score, joueur, projectiles, ennemis, pieces, etat
        niveau = 1
        score = 0
        joueur = Player(100, SOL_Y - 40)
        projectiles = pygame.sprite.Group()
        ennemis, pieces = creer_niveau(niveau)
        etat = "jeu"

    running = True
    while running:
        dt = clock.tick(FPS) / 1000

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if etat == "demarrage" and event.key in (pygame.K_RETURN, pygame.K_SPACE):
                    etat = "jeu"
                elif etat in ("victoire", "gameover") and event.key == pygame.K_r:
                    recommencer()
                elif etat == "jeu":
                    if event.key in (pygame.K_LEFT, pygame.K_a):
                        direction = -1
                    if event.key in (pygame.K_RIGHT, pygame.K_d):
                        direction = 1
                    if event.key == pygame.K_f and delai_tir <= 0:
                        projectiles.add(Projectile(joueur.rect.centerx, joueur.rect.centery, direction))
                        delai_tir = 0.3
        if delai_tir > 0:
            delai_tir -= dt

        if etat == "jeu":
            joueur.update(dt)
            projectiles.update(dt)
            ennemis.update(dt)

            touches = pygame.sprite.groupcollide(projectiles, ennemis, True, True)
            score += 20 * sum(len(v) for v in touches.values())

            if pygame.sprite.spritecollide(joueur, ennemis, False):
                joueur.toucher()

            ramassees = pygame.sprite.spritecollide(joueur, pieces, True)
            score += 10 * len(ramassees)

            if joueur.vies <= 0:
                etat = "gameover"
            elif not pieces and not ennemis:
                if niveau == 1:
                    niveau = 2
                    joueur.rect.topleft = (100, SOL_Y - 40)
                    projectiles.empty()
                    ennemis, pieces = creer_niveau(niveau)
                else:
                    etat = "victoire"

        ecran.fill(NOIR)
        if etat == "demarrage":
            ecran.blit(grande.render("MON JEU 2D", True, BLANC), (LARGEUR // 2 - 140, 180))
            ecran.blit(police.render("Flèches/WASD : bouger    Espace : sauter    F : tirer", True, BLANC), (140, 280))
            ecran.blit(police.render("Ramasse les pièces, élimine les ennemis, finis les 2 niveaux", True, BLANC), (110, 325))
            ecran.blit(police.render("Appuie sur Entrée pour commencer", True, BLANC), (LARGEUR // 2 - 190, 400))
        else:
            pygame.draw.rect(ecran, GRIS, (0, SOL_Y, LARGEUR, HAUTEUR - SOL_Y))
            pieces.draw(ecran)
            ennemis.draw(ecran)
            projectiles.draw(ecran)
            joueur.draw(ecran)
            ecran.blit(police.render(f"Niveau : {niveau}   Score : {score}   Vies : {joueur.vies}", True, BLANC), (10, 10))
            if etat == "victoire":
                ecran.blit(grande.render("VICTOIRE !", True, BLANC), (LARGEUR // 2 - 120, HAUTEUR // 2 - 40))
                ecran.blit(police.render(f"Score final : {score}   Appuie sur R pour rejouer", True, BLANC), (LARGEUR // 2 - 220, HAUTEUR // 2 + 30))
            elif etat == "gameover":
                ecran.blit(grande.render("GAME OVER", True, BLANC), (LARGEUR // 2 - 130, HAUTEUR // 2 - 40))
                ecran.blit(police.render(f"Score final : {score}   Appuie sur R pour rejouer", True, BLANC), (LARGEUR // 2 - 220, HAUTEUR // 2 + 30))

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()