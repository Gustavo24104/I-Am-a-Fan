from os import curdir

import pygame;
from aviao import *;
from fan import *;
from cenario import Cenario
import fan
import utils
import functools
import random
import inimigo

sprites = pygame.sprite.RenderPlain();
lista_arestas = []

def checar_colisoes(objs):
    # ordena com base do canto esquerdo
    objs.sort(key=lambda obj: obj.rect.left)
    # print(objs)
    colisoes = []
    
    for i in range(len(objs)):
        for j in range(i + 1, len(objs)):
            if(objs[j].rect.left > objs[i].rect.right):
                break 
            if(objs[i].rect.y < objs[j].rect.bottom and objs[i].rect.bottom > objs[j].rect.y):
                colisoes.append( (objs[i], objs[j]) )
    return colisoes


# 50% de chance de spawnar alguem
def try_spawn_enemy():
    candidatos = [inimigo,]
    rng = random.randint(1, 100)
    if(rng <= 50):
        pass

screen = pygame.display.set_mode((utils.LARGURA, utils.ALTURA))
pygame.mouse.set_visible(False)

# pygame.time.set_timer()

# clock = pygame.time.Clock()
cursor = Fan()
aviao = Aviao(utils.clock)
sprites.add(cursor)
sprites.add(aviao)
# = pygame.sprite.RenderPlain((cursor, aviao))
lista_arestas.append(cursor)
lista_arestas.append(aviao)
# = [cursor, aviao]
cenario = Cenario()

while True:
    utils.dt = utils.clock.tick(utils.TARGET_FPS) / 1000
    # print(utils.clock.get_fps())
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
    aviao.mouse_pressed = pygame.mouse.get_pressed()[0]
    cursor.mouse_pressed = pygame.mouse.get_pressed()[0]

    sprites.update()

    # camera: segue o aviao na horizontal (1/4 da tela)
    alvo = aviao.x + aviao.rect.width / 2 - utils.LARGURA / 2
    alvo = max(-utils.LIMITE_CAMERA, min(alvo, utils.LIMITE_CAMERA))
    utils.cam_x += (alvo - utils.cam_x) * min(1, 3 * utils.dt)

    cols = checar_colisoes(lista_arestas)
    if((aviao, cursor) in cols or (cursor, aviao) in cols):
        aviao.kill()

    cenario.desenhar_fundo(screen, utils.cam_x)
    # pygame.draw.line(screen, pygame.Color(255, 0, 0), (aviao.rect.x, aviao.rect.y), (cursor.rect.x, cursor.rect.y), 1) #TODO: voce tem um serio problema com linhas vermelhas
    # if aviao.alive():
        # screen.blit(aviao.image, aviao.rect)
    cenario.desenhar_frente(screen, utils.cam_x)
    sprites.draw(screen)
    # screen.blit(cursor.image, cursor.rect)
    pygame.display.flip()

pygame.quit()