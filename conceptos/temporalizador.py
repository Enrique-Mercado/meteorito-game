import pygame
import sys
from pygame.locals import *
from random import randint

pygame.init()
ventana = pygame.display.set_mode((400,300))
pygame.display.set_caption("mostrar texto")
colorFondo = (1,150,70)
colorFgura = (255,255,255)
colorPared = (255,0,123)
colorTexto = (255,254,253)
#variables  de movimiento
velocidad = 10
direccion = True
posX, posY = randint(1,399), randint(1,299)
posX2, posY2 = randint(1,399), randint(1,299)
lado = 40
cadena = "Prueba e collision"
sizeF = 20
tipograph = 'Impact'
#preparacion de fuente
fuente = pygame.font.SysFont(tipograph,sizeF)
texto = fuente.render(cadena, True, colorTexto)
while True:
    ventana.fill(colorFondo)
    #mostrar texto
    ventana.blit(texto, (300,10))
    #Tiempo
    tiempo = pygame.time.get_ticks() / 1000
    texto = fuente.render("Tiempo:" + str(tiempo),True,colorTexto)
    cuadro1 = pygame.draw.rect(
        ventana,colorFgura,(posX,posY, lado, lado))
    cuadro2 = pygame.draw.rect(
        ventana, colorPared, (posX2, posY2, lado, lado))
    #detecta colision
    if cuadro1.colliderect(cuadro2):
        #print(f'Collision!!! {posY2} : {posX2}')
        #cadena = f'Collision!!! {posY2} : {posX2}'
        #texto = fuente.render(cadena, True, colorTexto)
        posX2, posY2 = randint(1, 360), randint(1, 260)
        cuadro2.left = posX2 - (lado / 2)
        cuadro2.top = posY2 - (lado / 2)
    #deteccion de raton
    posX, posY =pygame.mouse.get_pos()
    posX= posX- (lado/2)
    posY = posY- (lado/2)
    for evento in pygame.event.get():
        if evento.type == QUIT:
            pygame.quit()
            sys.exit()
    pygame.display.update()
