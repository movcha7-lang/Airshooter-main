import pygame as pg
from elements import Health
import random
import math 

class GameScreen:
    def __init__(self, screen):
        self.screen = screen

    def start_game(self, plane):
        self.finish = False
        self.hp_bar = Health()
        self.player = plane
        self.player = pg.transform.scale(self.player, (250, 175))
        self.player_rect = self.player.get_rect(topleft=(400, 500))
        self.move_right = False
        self.move_left = False
        self.bullets = []
        self.count = 0

    def handle_event(self, event):
        if self.finish:
            return "Menu"
        if event.type == pg.KEYDOWN:
            if event.key == pg.K_LEFT:
                self.move_left = True
            elif event.key == pg.K_RIGHT:
                self.move_right = True
        elif event.type == pg.KEYUP:
            if event.key == pg.K_LEFT:
                self.move_left = False
            elif event.key == pg.K_RIGHT:
                self.move_right = False

        return None

    def update(self):
        if self.count == 10:
            self.count = 0
            for e in range(10):
                self.bullets.append(Bullet(self.player))
        self.count += 1

        for bullet in self.bullets:
            bullet.update()
            bullet.draw(self.screen)
        

    def handle(self):
        if self.move_right:
            self.player_rect.x += 10
        elif self.move_left:
            self.player_rect.x -= 10
        self.screen.fill((200, 230, 200))
        self.update()
        self.screen.blit(self.player, self.player_rect)
        event = self.hp_bar.handle(self.screen, 1)
        if event == "Finish":
            self.finish = True



class Bullet:

    def __init__(self, player):
        self.image = pg.Surface((100,100))
        self.image.fill((14, 110, 25))
        self.rect = self.image.get_rect(center = player.get_rect().center)
        self.direction = random.randint(60,120)
    
    def update(self):
        self.rect.x += 5
        self.rect.y -= math.tan(self.direction)*5

    
    def draw(self, screen):
        screen.blit(self.image, self.rect)
        

