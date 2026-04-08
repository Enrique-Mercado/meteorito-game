import pygame
import sys
from pygame.locals import *
from random import randint

pygame.init()
ventana = pygame.display.set_mode((600,500))
pygame.display.set_caption("Carga de imgagen  y posicion al azar")
colorFondo = (1,150,70)
colorRect= (255,55,00)
#Carga de imagen
imagen = pygame.image.load('C:\Cursos\pythonProject2\imagenes\player.png')
posX, posY = (10,10)
while True:
    ventana.fill(colorFondo)
    ventana.blit(imagen, (10,10))
    for i in range (10):
        posX, posY = randint(1,599), randint (1,499)
        pygame.draw.rect(ventana,colorRect,(posX,posY,50,30))
    for evento in pygame.event.get():
        if evento.type == QUIT:
            pygame.quit()
            sys.exit()
    pygame.display.update()
