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



# sempre spawna em y = 0, entao tem q ver o x
class Espinho(pygame.sprite.Sprite):
    def __init__(self, screen) -> None:
        self.screen = screen
        self.xSpawn = random.randint(0, screen.get_width() - 50) # penso q aparecer bem na borda nao eh mto legal
        self.size = screen.get_height()
        pygame.sprite.Sprite.__init__(self)
    
    def alertSpawn():
        