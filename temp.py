import json

a = {"Coins": 200, "Transport": "potushnolitak", 
     "Images": {
         "AllPlanes":{"potushnolitak":0, "1":100, "2":100},
         "Inventory":["potushnolitak", "2"]}}

with open("playerinfo.json", "w") as file:
    json.dump(a,file)
