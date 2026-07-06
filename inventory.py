import pygame as pg
from elements import *

class PlanesScreen:
    def __init__(self, screen, plane_images):
        self.screen = screen
        self.plane_images = plane_images
        self.planes = list(plane_images.keys())
        self.curr = 0
        self.exit_btn = Button("X", 940, 25, 30, 30, (160, 160, 230))

    def close_btn_handle(self, event):
        if event.type == pg.MOUSEBUTTONDOWN:
            if self.exit_btn.rect.collidepoint(pg.mouse.get_pos()):
                return "Menu"

    def list_handle(self, event):
        if event.type == pg.KEYDOWN and len(self.planes) > 0:
            if event.key == pg.K_LEFT:
                if not self.curr:
                    self.curr = len(self.planes)
                self.curr -= 1
            elif event.key == pg.K_RIGHT:
                self.curr += 1
                if self.curr == len(self.planes):
                    self.curr = 0


class InvScreen(PlanesScreen):
    def __init__(self, screen, plane_images):
        super().__init__(screen, plane_images)
        self.select_btn = Button("Обрати літак", 10, 575, 980, 110, (160, 160, 230))

    def handle_event(self, event):
        new_event = self.close_btn_handle(event)
        if new_event:
            return new_event
        self.list_handle(event)
        if event.type == pg.MOUSEBUTTONDOWN:
            if self.select_btn.rect.collidepoint(pg.mouse.get_pos()):
                return {"Transport": self.planes[self.curr]}
        return None

    def handle(self):
        self.screen.fill((200, 200, 230))
        self.screen.blit(self.plane_images[self.planes[self.curr]], (250, 200))
        self.screen.blit(self.exit_btn.image, self.exit_btn.rect)
        self.screen.blit(self.select_btn.image, self.select_btn.rect)
