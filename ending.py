import pygame as pg

class EndScreen:
    def __init__(self, screen):
        self.screen = screen
        self.font = pg.font.Font(None, 50)
        self.text = self.font.render("Поразка", True, (255, 255, 255))
        self.text_rect = self.text.get_rect(center = self.screen.get_rect().center)
        self.next_window = False


    def handle_event(self, event):
        if event.type == pg.MOUSEBUTTONDOWN or event.type == pg.KEYDOWN:
            self.next_window = True
        
        
    def handle(self):
        self.screen.fill(("#F24822"))
        self.screen.blit(self.text, self.text_rect)
        if self.next_window:
            return "Menu"
        else:
            return None


#F24822