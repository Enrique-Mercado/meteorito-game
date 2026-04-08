import pygame
from clases import disparo

class Nave(pygame.sprite.Sprite):
    def __init__(self):
        pygame.sprite.Sprite.__init__(self)
        self.imageNave = pygame.image.load('C:\Cursos\pythonProject2\imagenes\player.png')
        self.imageNave = pygame.transform.scale(self.imageNave, (100, 100))
        self.imageExplota = pygame.image.load('C:\Cursos\pythonProject2\imagenes/Nave_explosion.png')
        self.imageExplota = pygame.transform.scale(self.imageExplota, (100, 100))
        #Seleccion de hit box de la nave
        self.rect = self.imageNave.get_rect()
        #posicion inicial de la Nava
        self.rect.centerx = 250
        self.rect.centery = 690
        self.velocidad = 20
        self.vida = True
        self.listDisparo = []
        self.sonidoDisparo = pygame.mixer.Sound('C:\Cursos\pythonProject2\sonidos\laser_shot.mp3')

    def mover(self):
        if self.vida == True:
            if self.rect.left <=0:
                self.rect.left = 0
            elif self.rect.right > 490:
                self.rect.right = 490

    def disparar(self,x,y):
        if self.vida == True:
            misil = disparo.misil(x,y)
            self.listDisparo.append(misil)
            self.sonidoDisparo.play()
            #print('estoy disparando')



    def dibujar(self,superficie):
        if self.vida == True:
            superficie.blit(self.imageNave, self.rect)
        else:
            superficie.blit(self.imageExplota,self.rect)
