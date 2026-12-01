import pygame
import os

from pygame.transform import rotate
import utils
import numpy as np
import math

TAMANHO_CURSOR = 50
class Fan(pygame.sprite.Sprite):
    
    def __init__(self) -> None:
        self.velocidadeGiro = 5
        self.mouse_pressed = False
        pygame.sprite.Sprite.__init__(self)
        # self.image, self.rect = utils.loadImage("fan.png", -1, 0.1)
        self.image = pygame.Surface([TAMANHO_CURSOR, TAMANHO_CURSOR], pygame.SRCALPHA)
        # self.image.fill((0, 0, 0))
        # borda
        pygame.draw.circle(self.image, (119, 130, 139), (TAMANHO_CURSOR/2, TAMANHO_CURSOR/2), TAMANHO_CURSOR/2, 3)
        
        # fundo
        pygame.draw.circle(self.image, (28, 25, 35), (TAMANHO_CURSOR/2, TAMANHO_CURSOR/2), TAMANHO_CURSOR/2 - 3)
        
        # pás (cor azul ventilador)
        pygame.draw.polygon(self.image, (168, 205, 238), [(TAMANHO_CURSOR/2, TAMANHO_CURSOR/2), (TAMANHO_CURSOR/2 - 6, 3), (TAMANHO_CURSOR/2 + 6, 3)])                                    # cima
        pygame.draw.polygon(self.image, (168, 205, 238), [(TAMANHO_CURSOR/2, TAMANHO_CURSOR/2), (TAMANHO_CURSOR/2 - 6, TAMANHO_CURSOR - 3), (TAMANHO_CURSOR/2 + 6, TAMANHO_CURSOR - 3)])  # baixo
        pygame.draw.polygon(self.image, (168, 205, 238), [(TAMANHO_CURSOR/2, TAMANHO_CURSOR/2), (3, TAMANHO_CURSOR/2 - 6), (3, TAMANHO_CURSOR/2 + 6)])                                    # esquerda
        pygame.draw.polygon(self.image, (168, 205, 238), [(TAMANHO_CURSOR/2, TAMANHO_CURSOR/2), (TAMANHO_CURSOR - 3, TAMANHO_CURSOR/2 - 6), (TAMANHO_CURSOR - 3, TAMANHO_CURSOR/2 + 6)])  # direita
                                                                                                                        
        # bolinha nu meio
        pygame.draw.circle(self.image, (100, 140, 180), (TAMANHO_CURSOR/2, TAMANHO_CURSOR/2), 4)
        
        self.rect = self.image.get_rect();
        self.angulo = 0;
        self.original = np.array(pygame.PixelArray(self.image), dtype=np.uint32)
        
    def update(self):
        self.rect.topleft = pygame.mouse.get_pos()
        
        if (self.mouse_pressed):
            accel = 50 * utils.dt
            if (self.velocidadeGiro < 70):
                self.velocidadeGiro += accel
        else:
            if (self.velocidadeGiro > 0):
                self.velocidadeGiro -= 50 * utils.dt
            if(self.velocidadeGiro < 0):
                self.velocidadeGiro = 0
        self.angulo = (self.angulo + self.velocidadeGiro * utils.dt) % 360
        
        self.image = utils.rotacionar(self.original, self.angulo)
