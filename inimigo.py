from os import curdir

import pygame;
import utils
import functools
import random
import math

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
    def __init__(self, screen, player) -> None:
        self.screen = screen
        TAMANHO_ARANHA = 50
        self.image = pygame.Surface([TAMANHO_ARANHA, TAMANHO_ARANHA], pygame.SRCALPHA)
        self.rect = self.image.get_rect();
        pygame.draw.circle(self.image, (0, 0, 0), (TAMANHO_ARANHA/2, TAMANHO_ARANHA/2), TAMANHO_ARANHA/2)
        self.pulou = False
        self.player = player
        
        
        # fisica...
        self.GRAVIDADE_CONST = 700;
        self.MAX_SPEED = [1000, 1000]; # (x, y) ?
        self.MIN_SPEED = [-1000, -1000]; # (x, y) ?
        self.ATRITO = [0.4, 0.35]
        self.currSpeed = [0, 0]; # (x, y)
        self.accel = [0, 0]; # (x, y)



        xSpawn = random.randint(0, utils.LARGURA) + utils.cam_x
        ySpawn = random.randint(80, utils.CHAO - 50);
        
        self.x = xSpawn
        self.rect.x = round(self.x - utils.cam_x)
        self.rect.y = ySpawn
        self.tempo_spawn = pygame.time.get_ticks()
        
        self.size = screen.get_height()
        pygame.sprite.Sprite.__init__(self)
    
    def update(self):
        self.rect.x = round(self.x - utils.cam_x) # converte para coordenada de mundo
        
        if(self.pulou): # se pulou entao tem fisica...
            dt = utils.dt
            
            self.currSpeed[0] += self.accel[0] * dt
            self.currSpeed[1] += self.accel[1] * dt

            self.currSpeed[0] -= self.ATRITO[0] * self.currSpeed[0] * dt
            self.currSpeed[1] -= self.ATRITO[1] * self.currSpeed[1] * dt
            
                    
            if(self.currSpeed[0] > self.MAX_SPEED[0]):
                self.currSpeed[0] = self.MAX_SPEED[0]
            if(self.currSpeed[1] > self.MAX_SPEED[1]):
                self.currSpeed[1] = self.MAX_SPEED[1]
            
            if(self.currSpeed[0] < self.MIN_SPEED[0]):
                self.currSpeed[0] = self.MIN_SPEED[0]
            if(self.currSpeed[1] < self.MIN_SPEED[1]):
                self.currSpeed[1] = self.MIN_SPEED[1]
                
            self.x += self.currSpeed[0] * dt
            self.rect.y += self.currSpeed[1] * dt
            
            self.accel = [0, self.GRAVIDADE_CONST]
        else:
            tempo = pygame.time.get_ticks()
            if (tempo - self.tempo_spawn >= 3000):
                self.pulo()
        
    def desenha_teia(self):
        pygame.draw.line(self.screen, (255, 255, 255, 100), (self.rect.centerx, self.rect.y), (self.rect.centerx, 80), 3)
        
    def pulo(self):
        if(not self.pulou):
            self.pulou = True
            # encontrar direcao ate o player
            vecX = self.player.x - self.x
            vecY = self.player.y - self.rect.y 
            mag = math.sqrt((vecX**2 + vecY**2))
            self.currSpeed[0], self.currSpeed[1] = (vecX / mag) * 700, ( (vecY - 50) / mag) * 250