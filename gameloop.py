from inputs import ask_player_choice
from player_class import Player
from pokemon_maker import make_pokemon
from battle import pokemon_battle, Battle_Results
from render import clear_screen
from inputs import go_back_return
import math
import random

player = Player("John pokemon")
charizard = make_pokemon("charmander", level=5, move_names=["flamethrower"])
player.add_pokemon(charizard)

routes = {
    "route_1": {
        "route name": "Route 1",
        "possible_pokemon": [
            ("pidgey", 40),
            ("rattata", 30),
            ("oddish", 30),
            ("bellsprout", 30),
            ("dragonite", 100),
        ],
        "min_lvl": 2,
        "max_lvl": 4,
    },
    "route_100": {
        "route name": "Route_100",
        "possible_pokemon": [
            ("dragonite", 50),
            ("dratini", 10),
        ],
        "min_lvl": 50,
        "max_lvl": 100
    }
        
}

def make_wild_pokemon(route: dict):
    names = [name for name, weight in route["possible_pokemon"]]
    weights = [weight for name, weight in route["possible_pokemon"]]
    
    pokemon_name = random.choices(names, weights=weights, k=1)[0]
    level = random.randint(route["min_lvl"], route["max_lvl"])
    return make_pokemon(pokemon_name=pokemon_name, level=level)


route_options = list(routes.keys())

def go_to_grass(player: Player):
    while True:
        clear_screen()
        
        route = ask_player_choice(options=route_options, can_go_back=True, prompt="hvilken route?: ")
        if route.lower() == go_back_return:
            break
        
        wild_pokemon = make_wild_pokemon(routes[route])
        available_pokemon = player.get_available_pokemon()
        if available_pokemon == []:
            print(f"Du har ikke noen pokemon å kjempe, med.\nDra til pokecenter for å helbrede dine pokemon")
        else:
            your_pokemon = available_pokemon[0]
        
        result = pokemon_battle(your_pokemon, wild_pokemon, player)
        if result in (Battle_Results["WON"], Battle_Results["CAUGHT"]):
            player.add_
        
    

def go_to_pokecenter(player: Player):
    print("pokecenter: all your pokemon are healed")
    for pokemon in player.team:
        pokemon.revive_to_max()

options_info = {
    "grass": go_to_grass,
    "pokecenter": go_to_pokecenter,
}

location_options = list(options_info.keys())

def game_loop(player):
    while True:
        clear_screen()
        location = ask_player_choice(options=location_options, can_go_back=False, prompt="hvor vil du gå?: ")

        location_function = options_info[location]
        clear_screen()
        print(f"du gikk til {location}")
        print()

        location_function(player)

game_loop(player)