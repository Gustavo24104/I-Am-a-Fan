from os import curdir

import pygame;
import utils
import functools
import random

# Eu pensei em uma coluna de teia surgir meio aleatorio, dai pra quebrar tem 3 pontos, 
# onde a fan da um daninho quando encosta (tipo 1 de dano, e o treco tem 3 de dano) ai cada vez q a fan encosta ele treme um pouquinho e da o dano
# Mas dai tem que quebrar 3 pontos q tem 3 pontos de vida a cada ponto, dai a teia se desfaz
# 
# 
# 
# 
# da pra gente fazer tipo uma aranha voadora? ou sla, uma mariposa, dai ela meio q segue o aviao, papo freeze monsters(talvez o aviao emita luiz? possivelmente)
# segue o brainstorm 


class Aranha(pygame.sprite.Sprite):
    def __init__(self, screen) -> None:
        self.screen = screen
        TAMANHO_ARANHA = 50
        self.image = pygame.Surface([TAMANHO_ARANHA, TAMANHO_ARANHA], pygame.SRCALPHA)
        self.rect = self.image.get_rect();
        pygame.draw.circle(self.image, (0, 0, 0), (TAMANHO_ARANHA/2, TAMANHO_ARANHA/2), TAMANHO_ARANHA/2)
        self.pulou = False
        

        xSpawn = random.randint(0, utils.LARGURA) + utils.cam_x
        ySpawn = random.randint(80, utils.CHAO - 50);
        
        self.x = xSpawn
        self.rect.x = round(self.x - utils.cam_x)
        self.rect.y = ySpawn
        
        self.size = screen.get_height()
        pygame.sprite.Sprite.__init__(self)
    
    def update(self):
        self.rect.x = round(self.x - utils.cam_x) # converte para coordenada de mundo
        
        
    def desenha_teia(self):
        pygame.draw.line(self.screen, (255, 255, 255, 100), (self.rect.centerx, self.rect.y), (self.rect.centerx, 80), 3)