# arquivo para funcoes uteis no geral (por ex, aquelas usadas por vários objetos)

import pygame
import os

main_dir = os.path.split(os.path.abspath(__file__))[0]
data_dir = os.path.join(main_dir, "data")
clock = pygame.time.Clock()
dt = 0
TARGET_FPS = 120
cam_x = 0.0   

LARGURA, ALTURA = 1280, 720
LIMITE_CAMERA = LARGURA // 4   # a camera anda ate 1/4 da tela para cada lado
TETO = 0
CHAO = 592
PAREDE_ESQ = -LIMITE_CAMERA
PAREDE_DIR = LARGURA + LIMITE_CAMERA
event_fimDeJogo = pygame.event.custom_type()

def loadImage(name, colorkey=None, scale=1.0):
    fullname = os.path.join(data_dir, name)
    image = pygame.image.load(fullname)
    image = image.convert()

    size = image.get_size()
    size = (size[0] * scale, size[1] * scale)
    image = pygame.transform.scale(image, size)

    if colorkey is not None:
        if colorkey == -1:
            colorkey = image.get_at((0, 0))
        image.set_colorkey(colorkey, pygame.RLEACCEL)
    return image, image.get_rect()


#TODO: SOM?? vai botar som de vento? seria legal som de vento :D; e som de aranha? som de som. SOM DE TREMOR QUANDO TREMER; coloca uns sons então
def loadSound(name):
    class NoneSound:
        def play(self):
            pass

    if not pygame.mixer or not pygame.mixer.get_init():
        return NoneSound()

    fullname = os.path.join(data_dir, name)
    sound = pygame.mixer.Sound(fullname)

    return sound