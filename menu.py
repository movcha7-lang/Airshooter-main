import json
import pygame as pg
from elements import *

class MenuScreen:
    def __init__(self, screen, plane_image):
        self.screen = screen
        self.plane = plane_image
        self.start_btn = Button("START", 340, 575, 320, 150, (230, 160, 160))
        self.shop_btn = Button("SHOP", 10, 575, 320, 150, (230, 160, 160))
        self.inv_btn = Button("INVENTORY", 670, 575, 320, 150, (230, 160, 160))
        self.nex_window = None

    def handle_event(self, event):
        if event.type == pg.MOUSEBUTTONDOWN:
            if self.start_btn.rect.collidepoint(pg.mouse.get_pos()):
                return "Game"
            elif self.shop_btn.rect.collidepoint(pg.mouse.get_pos()):
                return "Shop"
            elif self.inv_btn.rect.collidepoint(pg.mouse.get_pos()):
                return "Inventory"
            else:
                return None
        return None


    def handle(self):
        self.screen.fill((230, 200, 200))
        self.screen.blit(self.plane, (250, 200))
        self.screen.blit(self.start_btn.image, self.start_btn.rect)
        self.screen.blit(self.shop_btn.image, self.shop_btn.rect)
        self.screen.blit(self.inv_btn.image, self.inv_btn.rect)
