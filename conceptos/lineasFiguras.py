import pygame
import sys
from pygame.locals import *

pygame.init()
ventana = pygame.display.set_mode((500,500))
pygame.display.set_caption("Titulo de la ventana")
#Colores
colorFondo = (1,150,70)
colorLinea = (255,128,0)
colorCirculo = (255,255,0)
colorFiguras = (255,0,255)
while True:
    ventana.fill(colorFondo)
    #Lineas
    pygame.draw.line(ventana,colorLinea,(30,30),(160,30),10)
    pygame.draw.line(ventana, colorCirculo, (30, 60), (130, 60), 10)
    pygame.draw.line(ventana, colorFiguras, (30, 90), (100, 90), 10)
    #Circulos
    pygame.draw.circle(ventana, colorLinea, (180, 180), 100,10)
    pygame.draw.circle(ventana, colorCirculo, (180, 180), 60, 10)
    pygame.draw.circle(ventana, colorFiguras, (180, 180), 20, 10)
    #figuras
    pygame.draw.rect(ventana, colorLinea, (400, 30, 100, 20))
    pygame.draw.polygon(ventana, colorFiguras,( (400, 150), (450, 150), (470,200), (380,200)))
    for evento in pygame.event.get():
        if evento.type == QUIT:
            pygame.quit()
            sys.exit()
    pygame.display.update()
