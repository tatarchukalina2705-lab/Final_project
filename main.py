from typing import Any
import pygame 
from settings import *
pygame.font.init()

pygame.init()
screen =pygame.display.set_mode((WINDOW_WIDTH,WINDOW_HEIGHT))

clock = pygame.Clock()
background =pygame.transform.smoothscale(pygame.image.load(BACKGROUND_IMAGE_PATH),(WINDOW_WIDTH,WINDOW_HEIGHT))

class GameSprite(pygame.sprite.Sprite):
    def __init__(self, image_path, x, y, w, h, speed= 0 ):
        super().__init__()
        
        self.speed = speed
        self.image = pygame.image.load(image_path).convert_alpha()
        self.image = pygame.transform.scale(pygame.image.load(image_path), (w, h,))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
    def reset(self,screen):
        screen.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def __init__(self, image_path, x, y, w, h, speed):
        super().__init__(image_path, x, y, w, h, speed)
        
    def move (self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP] and self.rect.top > 0:
            self.rect.y -= self.speed
        if keys[pygame.K_DOWN] and self.rect.bottom < WINDOW_HEIGHT:
            self.rect.y += self.speed
        if keys[pygame.K_LEFT]and self.rect.left > 0:
            self.rect.x -= self.speed    
        if keys[pygame.K_RIGHT] and self.rect.left < WINDOW_WIDTH:
             self.rect.x += self.speed   
player =Player(PLAYER_IMAGE, 400, 250, 90, 120, 5) 
run = True 

while run:
    clock.tick((FPS))
    screen.blit(background,(0,0))
    player.move()
    player.reset(screen)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
            
    pygame.display.update()
    
pygame.quit()