# Importando as dependencias necessaria
import pygame
from pygame.locals import *
from sys import exit

# Inicializando as variaveis da lib pygame
pygame.init()

# Desenhando a tela de jogo
tela_x = 1200
tela_y = 700
tela = pygame.display.set_mode((tela_x, tela_y))

# Loop do jogo, onde eventos e ações seram realizadas ao longo do jogo
while True:
    for evento in pygame.event.get():
        if evento.type == QUIT:
            exit()

    pygame.display.update()