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
    
    
    # Aplica rotacoes na pixel array da fan pra animar ela
    # entenda q o angulo eh passado em radianos
    def rotacionar(self, angulo):
        coss = math.cos(angulo)
        sen = math.sin(angulo)
        w, h = self.original.shape
        centroX = (w - 1) / 2.0
        centroY = (h - 1) / 2.0
        
        xs, ys = np.indices((w, h), dtype=np.float64)
        coords_dst = np.vstack([
        (xs - centroX).ravel(),
        (ys - centroY).ravel()
        ])
        
        R_inv = np.array([
        [ coss, sen],
        [-sen, coss]
        ])
        coords_src = R_inv @ coords_dst
        
        originalX = np.rint(coords_src[0] + centroX).astype(np.int32).reshape(w, h)
        originalY = np.rint(coords_src[1] + centroY).astype(np.int32).reshape(w, h)
        
        # pra nao dar index out of bounds
        mascara = (originalX >= 0) & (originalX < w) & (originalY >= 0) & (originalY < h)
        dst = np.zeros((w, h), dtype=np.uint32)
        dst[mascara] = self.original[originalX[mascara], originalY[mascara]]
        novo = pygame.Surface((w, h), pygame.SRCALPHA, self.image)
        pygame.surfarray.blit_array(novo, dst)
        
        return novo
    
    def update(self):
        pos = pygame.mouse.get_pos()
        self.rect.topleft = pos
        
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
        
        self.image = self.rotacionar(self.angulo)
        