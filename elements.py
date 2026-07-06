import pygame as pg

class Button:
    def __init__(self, text, x, y, w, h, color, f=50):
        self.image = pg.Surface((w, h))
        self.image.fill(color)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.font = pg.font.Font(None, f)
        self.text = self.font.render(text, True, (255, 255, 255))
        self.image.blit(self.text, self.text.get_rect(center=(w//2, h//2)))

class Coins:
    def __init__(self, screen, coins):
        self.screen = screen
        self.font = pg.font.Font(None, 30)
        self.coins = self.update(coins)

    def update(self, coins):
        return self.font.render(f"COINS: {coins}", True, (255, 255, 255))

    def handle(self, coins):
        self.coins = self.update(coins)
        self.screen.blit(self.coins, (25, 25))

class Health:
    def __init__(self):
        self.health = 100
        self.update(0)

    def update(self, wound):
        if self.health <= wound:
            return "Finish"
        self.health -= wound
        self.image = pg.Surface((2*self.health, 40))
        self.image.fill((0, 255, 0))
        return None


    def handle(self, screen, wound):
        event = self.update(wound)
        screen.blit(self.image, (780, 20))
        if event:
            return event
        return None


class Price:
    def __init__(self, price):
        self.image = pg.image.load("price.png").convert_alpha()
        self.image = pg.transform.scale(self.image, (245, 178))
        self.font = pg.font.Font(None, 54)
        self.text = self.font.render(str(price), True, (0, 0, 0))
        self.text_rect = self.text.get_rect(center=self.image.get_rect().center)
        self.text_rect.y += 10
        self.image.blit(self.text, self.text_rect)

    def draw(self, screen, coords):
        screen.blit(self.image, coords)
