from os import curdir

import pygame;
import utils
import functools
import random
import math


class Aranha(pygame.sprite.Sprite):
    def __init__(self, screen, player) -> None:
        self.screen = screen
        TAMANHO_ARANHA = 50
        self.image = pygame.Surface([TAMANHO_ARANHA, TAMANHO_ARANHA], pygame.SRCALPHA)
        self.rect = self.image.get_rect();
        self.desenhar(TAMANHO_ARANHA)
        self.pulou = False
        self.player = player
        
        
        # fisica...
        self.GRAVIDADE_CONST = 1200;
        self.MAX_SPEED = [1000, 1000]; # (x, y) ?
        self.MIN_SPEED = [-1000, -1000]; # (x, y) ?
        self.ATRITO = [0.8, 0.35]
        self.currSpeed = [0, 0]; # (x, y)
        self.accel = [0, 0]; # (x, y)



        xSpawn = random.randint(0, utils.LARGURA) + utils.cam_x
        ySpawn = random.randint(80, utils.CHAO - 50);
        
        self.x = xSpawn
        self.rect.x = round(self.x - utils.cam_x)

        self.y = -TAMANHO_ARANHA
        self.destino_y = ySpawn
        self.rect.y = self.y
        self.tempo_spawn = None       # comeca a contar quando terminar de descer
        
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
            
                    
            # if(self.currSpeed[0] > self.MAX_SPEED[0]):
            #     self.currSpeed[0] = self.MAX_SPEED[0]
            # if(self.currSpeed[1] > self.MAX_SPEED[1]):
            #     self.currSpeed[1] = self.MAX_SPEED[1]
            
            # if(self.currSpeed[0] < self.MIN_SPEED[0]):
            #     self.currSpeed[0] = self.MIN_SPEED[0]
            # if(self.currSpeed[1] < self.MIN_SPEED[1]):
            #     self.currSpeed[1] = self.MIN_SPEED[1]
                
            self.x += self.currSpeed[0] * dt
            self.y += self.currSpeed[1] * dt
            
            self.accel = [0, self.GRAVIDADE_CONST]
        
        elif self.y < self.destino_y and not self.pulou:
            self.y += 200 * utils.dt # muda o 150 pra mudar o quao rapido ela desce

        else:
            tempo = pygame.time.get_ticks()
            if self.tempo_spawn is None:
                self.tempo_spawn = tempo
            if (tempo - self.tempo_spawn >= 3000):
                self.pulo()

        self.rect.y = round(self.y)
        
    # aranha:
    def desenhar(self, T):
        # patinhas
        pygame.draw.rect(self.image, (0, 0, 0), (2, 16, 12, 3))
        pygame.draw.rect(self.image, (0, 0, 0), (2, 23, 12, 3))
        pygame.draw.rect(self.image, (0, 0, 0), (2, 30, 12, 3))
        pygame.draw.rect(self.image, (0, 0, 0), (T - 14, 16, 12, 3))
        pygame.draw.rect(self.image, (0, 0, 0), (T - 14, 23, 12, 3))
        pygame.draw.rect(self.image, (0, 0, 0), (T - 14, 30, 12, 3))
        # corpo
        pygame.draw.circle(self.image, (0, 0, 0), (T / 2, T / 2), 15)
        # olho
        pygame.draw.circle(self.image, (255, 255, 255), (T / 2 - 5, T / 2 + 3), 4)
        pygame.draw.circle(self.image, (255, 255, 255), (T / 2 + 5, T / 2 + 3), 4)
        # pupila
        pygame.draw.circle(self.image, (255, 0, 0), (T / 2 - 5, T / 2 + 4), 2)
        pygame.draw.circle(self.image, (255, 0, 0), (T / 2 + 5, T / 2 + 4), 2)

    def desenha_teia(self):
        altura = self.rect.centery    # vai do topo da tela ate o meio da aranha (o corpo cobre a ponta)
        if altura <= 0:               # aranha ainda acima da tela: sem teia
            return
        teia = pygame.Surface((3, altura), pygame.SRCALPHA)
        teia.fill((255, 255, 255, 100))
        self.screen.blit(teia, (self.rect.centerx - 1, 0))
        
    def pulo(self):
        if(not self.pulou):
            self.pulou = True
            # encontrar direcao ate o player
            vecX = self.player.x - self.x
            vecY = self.player.y - self.rect.y 
            mag = math.sqrt((vecX**2 + vecY**2))
            
            self.currSpeed[0] = (vecX / mag) * 700
            
            jump_correction = 100 if vecY < 0 else 0
            self.currSpeed[1] =  ( (vecY - jump_correction) / mag) * 250