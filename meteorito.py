import pygame
import sys
from pygame.locals import *
#ipotarr nuetras clases
from clases import jugaor
from clases import asteroide
from random import randint
import time

#variables

ANCHO = 1000
ALTO = 800
listaAsteroide = []
pygame.init()
puntos = 0
#booleano de juego
jugando = True
colorFondo = (1,150,70)
colorFuente = (120,200,40)
#funcion principal

#Carga de asteroides
def cargarAsteroides(x,y):
    meteoro = asteroide.Asteroide(x,y)
    listaAsteroide.append(meteoro)

def gameOver():
    global jugando
    jugando = False
    for meteoritos in listaAsteroide:
        listaAsteroide.remove(meteoritos)

def meteoritos():
    contador = 0
    global puntos
    ventana = pygame.display.set_mode((ANCHO,ALTO))
    #imagen de fondo
    fondo = pygame.image.load("C:\Cursos\pythonProject2\imagenes/fondo.png")
    imagen_full = pygame.transform.smoothscale(fondo, ventana.get_size())
    #Titulo
    pygame.display.set_caption("Meteoritos")
    #Crea objeto jugador
    nave = jugaor.Nave()
    #sonidos
    pygame.mixer.music.load('C:\Cursos\pythonProject2\sonidos\halo.mp3')
    pygame.mixer.music.play(3)
    colision = pygame.mixer.Sound('C:\Cursos\pythonProject2\sonidos\explosion.mp3')
    #fuente de marcador
    fuenteMarcador = pygame.font.SysFont('Arial',30)

    #Ciclo de juego
    while True:
        ventana.fill(colorFondo)
        ventana.blit(imagen_full, (0, 0))
        nave.dibujar(ventana)
        #tiempo
        tiempo = time.perf_counter()
        #Marcador
        if jugando == True:
            textoMarcador = fuenteMarcador.render("Puntos:"+ str(puntos),0,colorFuente)
            ventana.blit(textoMarcador,(10,10))
        #creamos asteroides
        if tiempo - contador > 1:
            contador = tiempo
            posX = randint(2,478)
            cargarAsteroides(posX,0)
        #comprobamos lista asteroide
        if len(listaAsteroide) > 0:
            for x in listaAsteroide:
                if jugando == True:
                    x.dibujar(ventana)
                    x.recorrido()
                    if x.rect.top > 800:
                        listaAsteroide.remove(x)
                    else:
                        if x.rect.colliderect(nave.rect):
                            listaAsteroide.remove(x)
                            colision.play()
                            nave.vida = False
                            print('Colision de meteorito')
                            gameOver()

        #Disparo de proyectil
        if len(nave.listDisparo) > 0:
            for x in nave.listDisparo:
                x.dibujar(ventana)
                x.recorrido()
                if x.rect.top < -10:
                    nave.listDisparo.remove(x)
                else:
                    for meteoritos in listaAsteroide:
                        if x.rect.colliderect(meteoritos.rect):
                            listaAsteroide.remove(meteoritos)
                            nave.listDisparo.remove(x)
                            puntos +=1
                            print('Colsioin de disparo')
        nave.mover()
        for evento in pygame.event.get():
            if evento.type == QUIT:
                pygame.quit()
                sys.exit()
            elif evento.type == pygame.KEYDOWN:
                if jugando == True:
                    if evento.key == K_LEFT:
                        nave.rect.left -= nave.velocidad
                    elif evento.key == K_RIGHT:
                        nave.rect.right += nave.velocidad
                    elif evento.key == K_SPACE:
                        x, y = nave.rect.center
                        nave.disparar(x, y)
        if jugando == False:
            fuenteGameOver = pygame.font.SysFont('Arial',50)
            textoGameOver = fuenteGameOver.render('GAME OVER',0,(255,0,0))
            ventana.blit(textoGameOver,(140,300))
            pygame.mixer.music.fadeout(3000)
            fuenteMarcador = pygame.font.SysFont('Impact', 60)
            textoMarcador = fuenteMarcador.render("Puntuacion: " + str(puntos), 0, colorFuente)
            ventana.blit(textoMarcador, (120, 200))
        pygame.display.update()
#Llamada a funcion principal
meteoritos()