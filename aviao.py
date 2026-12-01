from typing import overload

import os
import pygame
from pygame.event import get
import fan
import inimigo
import utils
import math
import numpy as np


class Aviao(pygame.sprite.Sprite):
    def __init__(self, clock) -> None:
        pygame.sprite.Sprite.__init__(self)
        png = pygame.image.load(os.path.join(utils.data_dir, "aviao_papel.png")).convert_alpha()
        self.w, self.h = png.get_size()
        # fiz a hitbox sendo um quadrado, pq se o aviao girar fica esquisito
        lado = int(math.hypot(self.w, self.h)) + 2
        quadrado = pygame.Surface((lado, lado), pygame.SRCALPHA)
        quadrado.blit(png, ((lado - self.w) // 2, (lado - self.h) // 2))
        self.original = np.array(pygame.PixelArray(quadrado), dtype=np.uint32)
        self.image = quadrado
        self.rect = self.image.get_rect()
        # posicao no MUNDO em float (o rect eh so a posicao na tela, em int)
        self.x = 600.0
        self.y = 300.0
        self.rect.x = 600
        self.rect.y = 300
        self.GRAVIDADE_CONST = 500;
        self.MAX_SPEED = [1000, 1000]; # (x, y) ?
        self.MIN_SPEED = [-1000, -1000]; # (x, y) ?
        self.ATRITO = [0.8, 0.35] # fiz uns testes e pareceu mais legal aplicar menos atrito na horizontal
        self.mouse_pressed = False
        self.currSpeed = [0, 0]; # (x, y)
        self.accel = [0, 0]; # (x, y)
        self.clock = clock

    # encontra a direcao ate outro ponto, retorna ela (normalizada) e a distancia
    def get_dir(self, x, y):
        vecX = x - self.x
        vecY = y - self.y
        mag = math.sqrt((vecX**2 + vecY**2))
        return vecX / mag, vecY / mag, mag
    
    # nao normaliza, ai normaliza no final pra decidir a direcao
    # cada vetor aqui eh a componente (x, y)
    # def calcula_aceleracao(self, lista_forcas):
    #     sumX = 0
    #     sumY = 0
    #     for forca in lista_forcas:
    #         sumX += forca[0]
    #         sumY += forca[1]
    #     mag = (sumX**2 + sumY**2)**(-0.5)
    #     self.accel[0], self.accel[1] = sumX * mag, sumY * mag

    def colidir_com_paredes(self):
        w, h = self.w, self.h
        # paredes (esquerda e direita)
        if self.x < utils.PAREDE_ESQ:
            self.x = utils.PAREDE_ESQ
            self.currSpeed[0] *= -0.3 #aviao eh empurrado um pouquinho pra tras, pra n bater e ficar parado (se bem que n sei se a gente vai matar se bater na parede neh, ha de se pensar)
        elif self.x + w > utils.PAREDE_DIR:
            self.x = utils.PAREDE_DIR - w
            self.currSpeed[0] *= -0.3
        # teto
        if self.y < utils.TETO:
            self.y = utils.TETO
            self.currSpeed[1] *= -0.1
        # chao
        elif self.y + h > utils.CHAO:
            self.y = utils.CHAO - h
            self.currSpeed[1] *= -0.1
            self.currSpeed[0] *= 0.8


    def colisao(self, outro):
        if(outro is fan.Fan):
            self.morrer()
        elif(outro is inimigo.Aranha):
            self.morrer()


    def morrer(self):
        pygame.event.post(pygame.event.Event(utils.event_fimDeJogo))
        self.kill()
        

    def update(self):
        dt = utils.dt
        # self.accel[1] = self.GRAVIDADE_CONST
        # self.accel[0] = 450
        
        if(self.mouse_pressed):
            mx, my = pygame.mouse.get_pos()
            # o mouse esta em coordenadas de tela; converte para o mundo
            mouseDirX, mouseDirY, dist = self.get_dir(mx + utils.cam_x, my)
            # print("distancia: " + str(dist))
            # mouseDirX, mouseDirY = self.get_dir(*pygame.mouse.get_pos())
            self.accel[0], self.accel[1] = mouseDirX * (-600 * (200/dist)), \
                (mouseDirY * (-1700 * (200/dist)) + self.GRAVIDADE_CONST)
        else:
            self.accel = [0, self.GRAVIDADE_CONST]
        
        self.currSpeed[0] += self.accel[0] * dt
        self.currSpeed[1] += self.accel[1] * dt

        self.currSpeed[0] -= self.ATRITO[0] * self.currSpeed[0] * dt
        self.currSpeed[1] -= self.ATRITO[1] * self.currSpeed[1] * dt

        # print("velocidade x: " + str(self.currSpeed[0] * dt))
        # print("velocidade y: " + str(self.currSpeed[1] * dt))
        
        if(self.currSpeed[0] > self.MAX_SPEED[0]):
            self.currSpeed[0] = self.MAX_SPEED[0]
        if(self.currSpeed[1] > self.MAX_SPEED[1]):
            self.currSpeed[1] = self.MAX_SPEED[1]
        
        if(self.currSpeed[0] < self.MIN_SPEED[0]):
            self.currSpeed[0] = self.MIN_SPEED[0]
        if(self.currSpeed[1] < self.MIN_SPEED[1]):
            self.currSpeed[1] = self.MIN_SPEED[1]
        
        # print("Minha velocidade: " + str(self.currSpeed))
        self.x += self.currSpeed[0] * dt
        self.y += self.currSpeed[1] * dt

        # paredes, teto e chao
        self.colidir_com_paredes()

        self.girar()

    # gira o aviao pra apontar na direcao em que ele esta indo
    def girar(self):
        vx, vy = self.currSpeed
        self.image = utils.rotacionar(self.original, math.atan2(vy, vx) + math.radians(30))
        self.rect = self.image.get_rect(center=(self.x - utils.cam_x + self.w / 2, self.y + self.h / 2)) #tem que deixar o centro no mesmo lugar