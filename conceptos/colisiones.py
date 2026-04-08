import pygame
import sys
from pygame.locals import *
from random import randint

pygame.init()
ventana = pygame.display.set_mode((400,300))
pygame.display.set_caption("movimiento raton")
colorFondo = (1,150,70)
colorFgura = (255,255,255)
colorPared = (255,0,123)
#variables  de movimiento
velocidad = 10
direccion = True
posX, posY = randint(1,399), randint(1,299)
posX2, posY2 = randint(1,399), randint(1,299)
lado = 40
while True:
    ventana.fill(colorFondo)
    cuadro1 = pygame.draw.rect(
        ventana,colorFgura,(posX,posY, lado, lado))
    cuadro2 = pygame.draw.rect(
        ventana, colorPared, (posX2, posY2, lado, lado))
    #detecta colision
    if cuadro1.colliderect(cuadro2):
        print(f'Collision!!! {posY2} : {posX2}')
        posX2, posY2 =  randint(1,399), randint(1,299)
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
