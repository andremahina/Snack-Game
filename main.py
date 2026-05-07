# Importando as depencias necessarias
import pygame 
from pygame.locals import *

from random import randint
from sys import exit


# Inicializando as variaveis globais da lib
pygame.init()

# Configurações da tela de jogo
tela_x = 1200
tela_y = 700
tela = pygame.display.set_mode((tela_x, tela_y))
pygame.display.set_caption('Snack game developer by André Mahina')

# Textos na tela, (Fonte, cor e tamanho)
fonte = pygame.font.SysFont('arial', 22, True)
pontos = 0
# Configuração dos objetos cobra e maçã
cobra_x = tela_x / 2 + 50
cobra_y = tela_y / 2 + 50

maca_x = randint(1, 11) * 100
maca_y = randint(1, 6) * 100

# Loop que mantem o jogo rodando até o usuario fechar a janela
while True:
    tela.fill((255, 255, 255)) # Cor da tela

    # Placar de pontuação
    mensagem = f'Pontos {pontos}'
    texto_formatado = fonte.render(mensagem, True, (0, 0, 0))

    # Capturando eventos ocorrendo no jogo
    for evento in pygame.event.get():
        if evento.type == QUIT:
            exit()

    cobra = pygame.draw.rect(tela, (10, 255, 10), (cobra_x, cobra_y, 100, 100), 0, 5) # Cobra
    maca = pygame.draw.rect(tela, (255, 10, 10), (maca_x, maca_y, 100, 100), 0, 5)

    # Controlando a movimentação da cobra pelo teclado 

    if pygame.key.get_pressed()[K_j]:
        cobra_x -= 1
    if pygame.key.get_pressed()[K_l]:
        cobra_x += 1
    if pygame.key.get_pressed()[K_i]:
        cobra_y -= 1
    if pygame.key.get_pressed()[K_k]:
        cobra_y += 1

    # Colisão entre a cobra e a maçã (Cobra comeu a maçã)
    if cobra.colliderect(maca):
        maca_x = randint(1, 11) * 100
        maca_y = randint(1, 6) * 100
        pontos += 1
        
    tela.blit(texto_formatado, (10, 10))

    pygame.display.update()