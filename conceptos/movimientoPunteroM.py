import pygame
import sys
from pygame.locals import *
from random import randint

pygame.init()
ventana = pygame.display.set_mode((400,300))
pygame.display.set_caption("movimiento raton")
colorFondo = (1,150,70)
colorFgura = (255,255,255)
#variables  de movimiento
velocidad = 10
direccion = True
posX, posY = randint(1,399), randint(1,299)
lado = 40
while True:
    ventana.fill(colorFondo)
    pygame.draw.rect(ventana,colorFgura,(posX,posY, lado, lado))
    #deteccion de raton
    posX, posY =pygame.mouse.get_pos()
    posX= posX- (lado/2)
    posY = posY- (lado/2)
    for evento in pygame.event.get():
        if evento.type == QUIT:
            pygame.quit()
            sys.exit()
    pygame.display.update()
