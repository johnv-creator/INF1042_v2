import pygame
from enemy import Ennemi
from collectible import Piece
from settings import SOL_Y


def creer_niveau(numero):
    if numero == 1:
        ennemis = pygame.sprite.Group(
            Ennemi(350, SOL_Y - 36, 300, 550, vitesse=120),
            Ennemi(650, SOL_Y - 36, 600, 780, vitesse=120),
        )
        pieces = pygame.sprite.Group(
            Piece(220, SOL_Y - 90), Piece(450, SOL_Y - 140),
            Piece(620, SOL_Y - 90), Piece(730, SOL_Y - 160),
        )
    else:
        ennemis = pygame.sprite.Group(
            Ennemi(250, SOL_Y - 36, 200, 420, vitesse=190),
            Ennemi(500, SOL_Y - 36, 450, 650, vitesse=190),
            Ennemi(700, SOL_Y - 36, 660, 790, vitesse=220),
        )
        pieces = pygame.sprite.Group(
            Piece(150, SOL_Y - 90), Piece(300, SOL_Y - 160),
            Piece(470, SOL_Y - 110), Piece(600, SOL_Y - 170),
            Piece(730, SOL_Y - 100),
        )
    return ennemis, pieces