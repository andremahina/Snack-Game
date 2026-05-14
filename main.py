# Importando as depencias necessarias
import pygame 
from pygame.locals import *

from random import randint
from sys import exit


# Inicializando as variaveis globais da lib
pygame.init()

# Sons
pygame.mixer_music.set_volume(0.1)
pygame.mixer_music.load('assets/sounds/fundo.mp3')
pygame.mixer_music.play(-1)

som_colisao = pygame.mixer.Sound('assets/sounds/smw_coin.wav')

# Configurações da tela de jogo
tela_x = 1200
tela_y = 700
tela = pygame.display.set_mode((tela_x, tela_y))
pygame.display.set_caption('Snack game developer by André Mahina')
framer = pygame.time.Clock()

# Textos na tela, (Fonte, cor e tamanho)
fonte = pygame.font.SysFont('arial', 22, True)
pontos = 0

# Configuração dos objetos cobra e maçã
cobra_x = tela_x / 2 + 50
cobra_y = tela_y / 2 + 50
cobra_corpo = []
tamanho = 5

x_controle = 20
y_controle = 0

def cobra_crescer(corpo):
    for parte in corpo:
        pygame.draw.rect(tela, (10, 255, 10), (parte[0], parte[1], 50, 50), 0)

maca_x = randint(1, 11) * 100
maca_y = randint(1, 6) * 100

velocidade = 50
# Loop que mantem o jogo rodando até o usuario fechar a janela
while True:
    framer.tick(10)
    tela.fill((255, 255, 255)) # Cor da tela

    # Placar de pontuação
    mensagem = f'Pontos {pontos}'
    texto_formatado = fonte.render(mensagem, True, (0, 0, 0))


    # Capturando eventos ocorrendo no jogo
    for evento in pygame.event.get():
        if evento.type == QUIT:
            exit()
        
        if evento.type == KEYDOWN:
            if evento.key == K_j:
                if x_controle == velocidade:
                    pass
                else:
                    x_controle = -velocidade
                    y_controle = 0

            elif evento.key == K_l:
                if x_controle == -velocidade:
                    pass
                else:
                    x_controle = velocidade
                    y_controle = 0
            elif evento.key == K_i:
                if y_controle == velocidade:
                    pass
                else:   
                    x_controle = 0
                    y_controle = -velocidade
            elif evento.key == K_k:
                if y_controle == -velocidade:
                    pass
                else:
                    x_controle = 0
                    y_controle = velocidade
        
    cobra_x += x_controle
    cobra_y += y_controle

    cobra = pygame.draw.rect(tela, (10, 255, 10), (cobra_x, cobra_y, 50, 50), 0) # Cobra
    maca = pygame.draw.rect(tela, (255, 10, 10), (maca_x, maca_y, 50, 50), 0, 5)

    # Colisão entre a cobra e a maçã (Cobra comeu a maçã)
    if cobra.colliderect(maca):
        maca_x = randint(1, 11) * 100
        maca_y = randint(1, 6) * 100
        pontos += 1
        som_colisao.play()
        tamanho += 1

    cabeca_cobra = []
    cabeca_cobra.append(cobra_x)
    cabeca_cobra.append(cobra_y)
    cobra_corpo.append(cabeca_cobra)

    cobra_crescer(cobra_corpo)
    if len(cobra_corpo) > tamanho:
        del cobra_corpo[0]
        
    tela.blit(texto_formatado, (10, 10))

    pygame.display.update()