from typing import Any
import pygame 
from settings import *
import random
pygame.font.init()

pygame.init()
screen =pygame.display.set_mode((WINDOW_WIDTH,WINDOW_HEIGHT))
clock = pygame.Clock()
background = pygame.transform.smoothscale(pygame.image.load(BACKGROUND_IMAGE_PATH),(WINDOW_WIDTH,WINDOW_HEIGHT))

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
             
class Enemy(GameSprite):
    def __init__(self, image_path, x, y, w, h, speed):
        super().__init__(image_path, x, y, w, h, speed)
        self.timer = 0
        self.direction = random.randint(1,4)
    def update(self):
        self.timer += 1
        if self.timer >= 60:
            self.direction = random.randint (1,4)   
            self.timer = 0
        if self.direction == 1:
           self.rect.x += self.speed 
           
        if self.direction == 2: 
           self.rect.x -= self.speed 
           
        if self.direction == 3:
           self.rect.y += self.speed 
           
        if self.direction == 4: 
            self.rect.y -= self.speed
            
        self.rect.clamp_ip(screen.get_rect())
        
        if self.rect.right >= WINDOW_WIDTH and self.direction == 1:
            self.direction = 2
        
        if self.rect.left <= 0 and self.direction == 2:
            self.direction = 1
         
        if self.rect.bottom >= WINDOW_HEIGHT and self.direction == 3:
            self.direction = 4
         
        if self.rect.top <= 0 and self.direction == 4:
            self.direction = 3
             
                
     #   if self.rect.bottom >= WINDOW_HEIGHT or self.rect.top <= 0:
    #        self.direction = random.choice([3,4])
            
            
 #           self.speed = -self.speed
                          
player = Player(PLAYER_IMAGE, 400, 250, 90, 120, 5) 
coin = GameSprite(COIN_IMAGE,200, 150, 35, 35)
enemy1 = Enemy(ENEMY_IMAGE, random.randint(50, 300), random.randint( 50, 400,), 60, 60, 3)
enemy2 = Enemy(ENEMY_IMAGE, random.randint(550, 800), random.randint( 50, 400,), 60, 60, -3)
font = pygame.font.Font(None, 36)

coins = 0
run = True 
finish = False
win = False

while run:
    clock.tick((FPS))
    screen.blit(background,(0,0))
    
    if not finish:
       player.move()
       enemy1.update()
       enemy2.update()
       
       if pygame.sprite.collide_rect(player, enemy1) or pygame.sprite.collide_rect(player,enemy2):
           finish = True
           win = False
       elif pygame.sprite.collide_rect(player,coin):
          coins += 1
          coin.rect.x = random.randint(50, 800)
          coin.rect.y = random.randint(50, 400)

          if coins == 5:
              finish = True
              win = True 
              
    player.reset(screen)
    coin.reset(screen)
    enemy1.reset(screen)
    enemy2.reset(screen)    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
            
    text = font.render("Coins: "+ str(coins) + "/5", True,(255, 255, 255))
    screen.blit(text, (20, 20))
    
    if  finish and win:
        win_text =font.render("YOU WIN!!!", True, (255, 255, 0)) 
        screen.blit(win_text, (380,220))
           
    elif finish:
            lose_text = font.render("GAME OVER!:(", True,(255, 0, 0)) 
            screen.blit(lose_text, (360, 220))
           
    pygame.display.update()
    
pygame.quit()