import json
import pygame as pg
import ending
import game
import inventory
import menu
import shop
from elements import Coins

def update_playerinfo(coins=0,transport="", inv=None):
    DATA = {}
    with open("playerinfo.json", "r") as file:
        DATA = json.load(file)
    if transport:
        DATA["Transport"] = transport
    if inv:
        DATA["Images"]["Inventory"].append(inv)
    if coins:
        DATA["Coins"] += coins
    with open("playerinfo.json", "w") as file:
        json.dump(DATA, file)
    return DATA

DATA = update_playerinfo()


pg.init()
screen = pg.display.set_mode((1000,750))

pg.mixer.music.load("background.mp3")
pg.mixer.music.set_volume(0.01)
pg.mixer.music.play(-1)

COINS = Coins(screen, DATA["Coins"])
IMAGES = shop.PlaneImage(DATA["Images"])
screens = {"Menu": menu.MenuScreen(screen, IMAGES.all_planes[DATA["Transport"]]),
           "Ending": ending.EndScreen(screen),
           "Game": game.GameScreen(screen),
           "Inventory": inventory.InvScreen(screen, IMAGES.accessable),
           "Shop": shop.ShopScreen(screen, IMAGES.all_planes, IMAGES.accessable, IMAGES.prices)}

window = "Menu"

clock = pg.time.Clock()
running = True
while running:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        if window != "Shop":
            new_event = screens[window].handle_event(event)
        else:
            new_event = screens[window].handle_event(event, DATA["Coins"])
        if type(new_event) == str:
            if new_event == "No money":
                continue
            window = new_event
            if window == "Game":
                screens["Game"].start_game(screens["Menu"].plane)
        if type(new_event) == dict:
            if "Transport" in new_event:
                DATA = update_playerinfo(transport=new_event["Transport"])
                screens["Menu"].plane = IMAGES.accessable[DATA["Transport"]]
            elif "Purchase" in new_event:
                DATA = update_playerinfo(inv=new_event["Purchase"])
                screens["Inventory"].plane_images[new_event["Purchase"]] = \
                    IMAGES.all_planes[new_event["Purchase"]]
                screens["Inventory"].planes.append(new_event["Purchase"])
                screens["Shop"].inventory_planes[new_event["Purchase"]] = \
                    IMAGES.all_planes[new_event["Purchase"]]
            if "Money" in new_event:
                DATA = update_playerinfo(coins=new_event["Money"])


    game_event = screens[window].handle()
    if window == "Game" and type(game_event) == dict and "Money" in game_event:
        DATA = update_playerinfo(coins=game_event["Money"])
    if window == "Game" and screens["Game"].finish:
        window = "Ending"
    COINS.handle(DATA["Coins"])


    pg.display.flip()
    clock.tick(30)
pg.quit()