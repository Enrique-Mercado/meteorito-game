import pygame
class misil(pygame.sprite.Sprite):
    def __init__(self, posX, posY):
        pygame.sprite.Sprite.__init__(self)
        self.imagenMisil = pygame.image.load('C:\Cursos\pythonProject2\imagenes\misil.png')
        self.imagenMisil = pygame.transform.scale( self.imagenMisil, (50, 20))
        self.imagenMisil = pygame.transform.rotate(self.imagenMisil, 90)
        self.rect = self.imagenMisil.get_rect()
        self.velocidadDisparo = 5
        self.rect.top = posY
        self.rect.left = posX
    def recorrido(self):
        self.rect.top = self.rect.top - self.velocidadDisparo

    def dibujar (self,superficie):
        superficie.blit(self.imagenMisil, self.rect)
