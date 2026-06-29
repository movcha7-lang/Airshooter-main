import pygame as pg

class PlaneImage:
    def __init__(self, images_info):
        self.all_planes = {}
        self.accessable = {}
        self.prices = images_info["AllPlanes"]

        for name in images_info["AllPlanes"].keys():
            img = pg.image.load(f"{name}.jpg").convert()
            img = pg.transform.scale(img, (500, 300))
            font = pg.font.Font(None, 24)
            text = font.render(name, True, (255, 255, 255))
            surf = pg.Surface((500, 350), pg.SRCALPHA)
            surf.blit(img, (0, 0))
            surf.blit(text, text.get_rect(center=(250, 320)))
            self.all_planes[name] = surf

        for name in self.all_planes.keys():
            if name in images_info["Inventory"]:
                self.accessable[name] = self.all_planes[name]


class ShopScreen:
    def __init__(self, screen, plane_images, plane_prices):
        self.screen = screen

    def handle_event(self, event):
        return None

    def handle(self):
        self.screen.fill((230, 200, 230))
