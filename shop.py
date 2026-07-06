import pygame as pg
from inventory import InvScreen
from elements import Button, Price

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


class ShopScreen(InvScreen):
    def __init__(self, screen, plane_images, inventory_planes, plane_prices):
        super().__init__(screen, plane_images)
        self.plane_prices = plane_prices
        self.inventory_planes = inventory_planes
        self.buy_btn = Button("Купити літак", 10, 575, 980, 110, (160, 160, 230))
        self.owned_btn = Button("В інвентарі", 10, 575, 980, 110, (180, 180, 230))

    def handle_event(self, event, coins):
        new_event = self.close_btn_handle(event)
        if new_event:
            return new_event
        self.list_handle(event)
        if self.planes[self.curr] not in self.inventory_planes and event.type == pg.MOUSEBUTTONDOWN:
            price = -1 * self.plane_prices[self.planes[self.curr]]
            if coins + price < 0:
                return "No money"
            if self.buy_btn.rect.collidepoint(pg.mouse.get_pos()):
                return {"Purchase": self.planes[self.curr],
                        "Money": price}
        return None

    def handle(self):
        self.screen.fill((200, 200, 230))
        self.screen.blit(self.plane_images[self.planes[self.curr]], (250, 200))
        self.screen.blit(self.exit_btn.image, self.exit_btn.rect)
        if self.planes[self.curr] not in self.inventory_planes:
            self.screen.blit(self.buy_btn.image, self.buy_btn.rect)
            Price(self.plane_prices[self.planes[self.curr]]).draw(self.screen, (610, 130))
        else:
            self.screen.blit(self.owned_btn.image, self.owned_btn.rect)
