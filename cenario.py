    # cada camada eh uma imagem mais larga que a tela; a cada frame ela so eh transladada:
    # x_tela = -margem - cam_x * fator
    # paralax < 1  -> fica atras do aviao
    # paralax = 1  ->  (chao)
    # paralax > 1  -> na frente do aviao

import os
import pygame
import utils

class Camada:
    def __init__(self, arquivo, paralax, cor):
        img = pygame.image.load(os.path.join(utils.data_dir, "bg", arquivo)).convert_alpha()
        escala = utils.ALTURA // img.get_height()
        self.img = pygame.transform.scale(img, (img.get_width() * escala, img.get_height() * escala))
        # noite: multiplica cada pixel por uma cor mais escura
        self.img.fill(cor + (255,), special_flags=pygame.BLEND_RGBA_MULT)
        self.fator = paralax
        self.margem = (self.img.get_width() - utils.LARGURA) / 2

    def desenhar(self, tela, cam_x):
        tela.blit(self.img, (round(-self.margem - cam_x * self.fator), 0))


class Cenario:
    def __init__(self): 
        self.fundo = [Camada("parede.png", 0.3, (60, 70, 100)), Camada("moveis.png",  0.6,  (75, 85, 115)),
                      Camada("coluna.png",   0.8,  (100, 108, 135)), Camada("chao.png",   1.0,  (100, 108, 135))] #Basicamente o paralax eh a velocidade em que a camada mexe com a camera
        
        self.frente = [Camada("escuro.png", 1.3, (40, 45, 60)), Camada("cordas.png",   1.3, (150, 160, 180))]

    def desenhar_fundo(self, tela, cam_x):
        for camada in self.fundo:
            camada.desenhar(tela, cam_x)

    def desenhar_frente(self, tela, cam_x):
        for camada in self.frente:
            camada.desenhar(tela, cam_x)
