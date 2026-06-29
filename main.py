import json
import pygame as pg
import ending
import game
import inventory
import menu
import shop
from elements import Coins

def update_playerinfo(transport="", inv=[]):
    DATA = {}
    with open("playerinfo.json", "r") as file:
        DATA = json.load(file)
    if transport:
        DATA["Transport"] = transport
    if inv:
        DATA["Images"]["Inventory"] = inv
    with open("playerinfo.json", "w") as file:
        json.dump(DATA, file)
    return DATA

DATA = update_playerinfo()


pg.init()
screen = pg.display.set_mode((1000,750))

COINS = Coins(screen, DATA["Coins"])
IMAGES = shop.PlaneImage(DATA["Images"])
screens = {"Menu": menu.MenuScreen(screen, IMAGES.all_planes[DATA["Transport"]]),
           "Ending": ending.EndScreen(screen),
           "Game": game.GameScreen(screen),
           "Inventory": inventory.InvScreen(screen, IMAGES.accessable),
           "Shop": shop.ShopScreen(screen, IMAGES.all_planes, IMAGES.prices)}

window = "Menu"

clock = pg.time.Clock()
running = True
while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        new_event = screens[window].handle_event(event)
        if type(new_event) == str:
            window = new_event
            if window == "Game":
                screens["Game"].start_game(screens["Menu"].plane)
        if type(new_event) == dict:
            if "Transport" in new_event:
                update_playerinfo(transport=new_event["Transport"])
                screens["Menu"].plane = IMAGES.accessable[DATA["Transport"]]


    screens[window].handle()

    with open("playerinfo.json", "r") as file:
        DATA = json.load(file)
    COINS.handle(DATA["Coins"])


    pg.display.flip()
    clock.tick(30)
pg.quit()
