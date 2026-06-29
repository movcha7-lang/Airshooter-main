import pygame as pg
from elements import Health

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

    def handle(self):
        if self.move_right:
            self.player_rect.x += 10
        elif self.move_left:
            self.player_rect.x -= 10
        self.screen.fill((200, 230, 200))
        self.screen.blit(self.player, self.player_rect)
        event = self.hp_bar.handle(self.screen, 1)
        if event == "Finish":
            self.finish = True
