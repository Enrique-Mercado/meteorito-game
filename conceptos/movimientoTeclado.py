import pygame
import sys
from pygame.locals import *
from random import randint

pygame.init()
ventana = pygame.display.set_mode((400,300))
pygame.display.set_caption("movimiento Teclado")
colorFondo = (1,150,70)
colorFgura = (255,255,255)
#variables  de movimiento
velocidad = 10
direccion = True
posX, posY = randint(1,399), randint(1,299)
while True:
    ventana.fill(colorFondo)
    pygame.draw.rect(ventana,colorFgura,(posX,posY, 40, 40))

    for evento in pygame.event.get():
        if evento.type == QUIT:
            pygame.quit()
            sys.exit()
        #detectar pulsacion teclas
        elif evento.type == pygame.KEYDOWN:
            if evento.key == K_LEFT:
                posX -= velocidad
                if posX < 0:
                    posX = 0
            elif evento.key == K_RIGHT:
                posX += velocidad
                if posX > (400-40):
                    posX = 400-40
            elif evento.key == K_UP:
                posY -= velocidad
                if posY < 0:
                    posY = 0
            elif evento.key == K_DOWN:
                posY += velocidad
                if posX > (300-40):
                    posX = 300-40

    pygame.display.update()
