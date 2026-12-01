from os import curdir
import os

import pygame;
from aviao import *;
from fan import *;
from cenario import Cenario
import fan
import utils
import functools
import random
import inimigo


pygame.init()
sprites = pygame.sprite.RenderPlain();
aranhas = pygame.sprite.Group()
lista_arestas = []
screen = pygame.display.set_mode((utils.LARGURA, utils.ALTURA), pygame.SRCALPHA)
start = 0
end = 0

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
                colisoes.append( (objs[i], objs[j]))
                if(objs[i] == aviao):
                    aviao.colisao(type(objs[j]))
                if(objs[j] == aviao):
                    aviao.colisao(type(objs[i]))
    return colisoes


# 50% de chance de spawnar alguem
def try_spawn_enemy():
    candidatos = [inimigo.Aranha,]
    rng = random.randint(1, 100)
    if(rng <= 100):
        novo = random.choice(candidatos)(screen, aviao)
        sprites.add(novo)
        lista_arestas.append(novo)
        if(type(novo) is inimigo.Aranha):
            aranhas.add(novo)


def reiniciar_jogo():
    global start
    sprites.empty()
    lista_arestas.clear()
    aranhas.empty()
    utils.cam_x = 0
    
    novo_cursor = Fan()
    novo_aviao = Aviao(utils.clock)
    
    sprites.add(novo_cursor, novo_aviao)
    lista_arestas.extend([novo_cursor, novo_aviao])
    pygame.event.clear([evento_inimigo, utils.event_fimDeJogo])
    pygame.time.set_timer(evento_inimigo, 3000)
    start = pygame.time.get_ticks()
    
    return novo_aviao, novo_cursor

pygame.mouse.set_visible(False)

evento_inimigo = pygame.event.custom_type()
pygame.time.set_timer(evento_inimigo, 3000) # a cada 3 segs tenta spawnar um inimigo

# cursor = Fan()
# aviao = Aviao(utils.clock)
# sprites.add(cursor)
# sprites.add(aviao)
# lista_arestas.append(cursor)
# lista_arestas.append(aviao)

aviao, cursor = reiniciar_jogo()
cenario = Cenario()
jogando = True

tela_morte = pygame.Surface((utils.LARGURA, utils.ALTURA), pygame.SRCALPHA)
tela_morte.fill((0, 0, 0, 160)) 
FONTE = os.path.join(utils.data_dir, "Silkscreen.ttf")   # fonte pixelada (licenca OFL)
fonte_titulo = pygame.font.Font(FONTE, 56)
fonte_sub = pygame.font.Font(FONTE, 24)
fonte_pontos = pygame.font.Font(FONTE, 24)
fonte_timer = pygame.font.Font(FONTE, 32)


while True:
    utils.dt = utils.clock.tick(utils.TARGET_FPS) / 1000
    # print(utils.clock.get_fps())
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
        if event.type == evento_inimigo and jogando:
            try_spawn_enemy()
        if event.type == utils.event_fimDeJogo:
            end = pygame.time.get_ticks()
            sprites.remove(aviao)
            lista_arestas.clear()
            jogando = False
            screen.fill((0, 0, 0))
        if event.type == pygame.KEYDOWN and event.key == pygame.K_r and not jogando:
            aviao, cursor = reiniciar_jogo()
            jogando = True
            
    if (jogando):
        aviao.mouse_pressed = pygame.mouse.get_pressed()[0]
        cursor.mouse_pressed = pygame.mouse.get_pressed()[0]
        # camera: segue o aviao na horizontal (1/4 da tela)
        alvo = aviao.x + aviao.rect.width / 2 - utils.LARGURA / 2
        alvo = max(-utils.LIMITE_CAMERA, min(alvo, utils.LIMITE_CAMERA))
        utils.cam_x += (alvo - utils.cam_x) * min(1, 3 * utils.dt)

        sprites.update()
        cols = checar_colisoes(lista_arestas)
        cenario.desenhar_fundo(screen, utils.cam_x)
        for a in aranhas:
            if(not a.pulou):
                a.desenha_teia();

    sprites.draw(screen)
    cenario.desenhar_frente(screen, utils.cam_x)
    
    if (jogando):
        # timer no canto de cima a direita
        tempo = (pygame.time.get_ticks() - start) / 1000
        txt_timer = fonte_timer.render(f"{tempo:.1f}s", False, (255, 255, 255))
        screen.blit(txt_timer, txt_timer.get_rect(topright=(utils.LARGURA - 20, 20)))

    if (not jogando):
        pontuacao = ((end - start) * 2) // 1000 # 2 pontos por segundo vivo
        screen.blit(tela_morte, (0, 0))
        txt_titulo = fonte_titulo.render("Você perdeu! :(", False, (255, 80, 80))
        txt_sub = fonte_sub.render( "Aperte R para reiniciar!", False, (240, 240, 240)) 
        txt_pontos = fonte_pontos.render("Pontuação: " + str(pontuacao) + " pontos", False, (240, 240, 240)) # TODO: Adicionar pontuacao
        screen.blit(txt_titulo, txt_titulo.get_rect(center=(utils.LARGURA // 2, utils.ALTURA // 2 - 30)))
        screen.blit(txt_sub, txt_sub.get_rect(center=(utils.LARGURA // 2, utils.ALTURA // 2 + 30))) 
        screen.blit(txt_pontos, txt_pontos.get_rect(center=(utils.LARGURA // 2, utils.ALTURA // 2 + 60))) 
    
    pygame.display.flip()

pygame.quit()