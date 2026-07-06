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
        self.count = 6
        self.enemies = []
        self.enemy_bullets = []
        self.enemy_count = 0
        self.coins_earned = 0

    def handle_event(self, event):
        if self.finish:
            return "Ending"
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
        if self.count == 6:
            self.count = 0
            for _ in range(10):
                self.bullets.append(Bullet(self.player_rect))
        self.count += 1

        for bullet in self.bullets:
            bullet.update()
            bullet.draw(self.screen)

        if self.enemy_count == 0:
            self.enemy_count = 12
            for _ in range(2):
                x = random.randint(0, 950)
                self.enemies.append(Enemy(x))
        self.enemy_count -= 1

        for enemy in self.enemies:
            enemy.update()
            enemy.draw(self.screen)
            if random.randint(0, 60) == 0:
                self.enemy_bullets.append(EnemyBullet(enemy.rect))

        for ebullet in self.enemy_bullets:
            ebullet.update()
            ebullet.draw(self.screen)

        for bullet in self.bullets[:]:
            for enemy in self.enemies[:]:
                if bullet.rect.colliderect(enemy.rect):
                    self.bullets.remove(bullet)
                    if enemy.take_hit():
                        self.enemies.remove(enemy)
                        self.coins_earned += 3
                    break

        for ebullet in self.enemy_bullets[:]:
            if ebullet.rect.colliderect(self.player_rect):
                self.enemy_bullets.remove(ebullet)
                if self.hp_bar.update(3) == "Finish":
                    self.finish = True

        self.bullets = [b for b in self.bullets if -10 < b.rect.y < 760]
        self.enemies = [e for e in self.enemies if e.rect.y < 760]
        self.enemy_bullets = [b for b in self.enemy_bullets if b.rect.y < 760]


    def handle(self):
        if self.move_right:
            self.player_rect.x += 10
        elif self.move_left:
            self.player_rect.x -= 10
        self.screen.fill((200, 230, 200))
        self.update()
        self.screen.blit(self.player, self.player_rect)
        self.screen.blit(self.hp_bar.image, (780, 20))

        coins = self.coins_earned
        self.coins_earned = 0
        if coins:
            return {"Money": coins}
        return None



class Bullet:
    def __init__(self, player):
        self.image = pg.Surface((8,8))
        self.image.fill((14, 110, 25))
        self.rect = self.image.get_rect(center = player.center)
        self.direction = random.randint(60,120)

    def update(self):
        self.rect.y -= 10 * math.sin(math.radians(self.direction))
        self.rect.x += 10 * math.cos(math.radians(self.direction))

    def draw(self, screen):
        screen.blit(self.image, self.rect)


class Enemy:
    def __init__(self, x):
        self.image = pg.Surface((80, 50))
        self.image.fill((220, 30, 30))
        self.rect = self.image.get_rect(topleft=(x, -50))
        self.speed = random.randint(1, 3)
        self.hp = 15

    def update(self):
        self.rect.y += self.speed

    def take_hit(self):
        self.hp -= 1
        return self.hp <= 0

    def draw(self, screen):
        screen.blit(self.image, self.rect)


class EnemyBullet:
    def __init__(self, enemy_rect):
        self.image = pg.Surface((8, 8))
        self.image.fill((220, 30, 30))
        self.rect = self.image.get_rect(center=enemy_rect.center)

    def update(self):
        self.rect.y += 8

    def draw(self, screen):
        screen.blit(self.image, self.rect)