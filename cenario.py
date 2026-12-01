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
        # tudo menos a janela eh escuro, dai parece que tem luz
        self.fundo = [Camada("parede.png", 0.3, (50, 60, 80)), Camada("janela.png", 0.3, (175, 190, 210)),
                      Camada("moveis.png",  0.6,  (62, 72, 92)), Camada("coluna.png",   0.8,  (92, 100, 120)),
                      Camada("chao.png",   1.0,  (88, 96, 116))] #Basicamente o paralax eh a velocidade em que a camada mexe com a camera
        
        self.frente = [Camada("escuro.png", 1.3, (40, 45, 60)), Camada("cordas.png",   1.3, (150, 160, 180))]

        # a luz da luz eh 3 trapezios dentro do outro, um mais claro do que o outro
        self.parede = self.fundo[1] # tem o mesmo paralax da janela
        self.luz = pygame.Surface(self.parede.img.get_size())
        pygame.draw.polygon(self.luz, (8, 8, 8), [(652, 136), (852, 136), (1172, 592), (572, 592)])
        pygame.draw.polygon(self.luz, (15, 15, 15), [(680, 136), (824, 136), (1088, 592), (656, 592)])
        pygame.draw.polygon(self.luz, (30, 30, 30), [(707, 136), (797, 136), (1007, 592), (737, 592)])

    def desenhar_fundo(self, tela, cam_x):
        for camada in self.fundo:
            camada.desenhar(tela, cam_x)
        # luz da lua, na mesma posicao da parede
        tela.blit(self.luz, (round(-self.parede.margem - cam_x * self.parede.fator), 0), special_flags=pygame.BLEND_RGB_ADD)

    def desenhar_frente(self, tela, cam_x):
        for camada in self.frente:
            camada.desenhar(tela, cam_x)
