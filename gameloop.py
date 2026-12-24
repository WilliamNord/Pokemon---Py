from inputs import ask_player_choice
from player_class import Player
from pokemon_maker import make_pokemon
from battle import pokemon_battle, Battle_Results
from render import clear_screen
from inputs import go_back_return
from settings import sleep_time
import math
import random
import time

player = Player("John pokemontrainer")
charmander = make_pokemon("charmeleon", level=37, move_names=["flamethrower"])
player.add_pokemon(charmander)

routes = {
    "route_1": {
        "route name": "Route 1",
        "possible_pokemon": [
            ("pidgey", 40), ("rattata", 30), ("oddish", 15), ("bellsprout", 15),
        ],
        "min_lvl": 2,
        "max_lvl": 4,
        "requires": [],
    },

    "route_2": {
        "route name": "Route 2",
        "possible_pokemon": [
            ("pidgey", 25), ("rattata", 20), ("oddish", 15),
            ("bellsprout", 15), ("caterpie", 15), ("weedle", 10),
        ],
        "min_lvl": 5,
        "max_lvl": 9,
        "requires": [("route_1", 5)],
    },

    "route_3": {
        "route name": "Route 3",
        "possible_pokemon": [
            ("zubat", 40), ("geodude", 30), ("machop", 15), ("clefairy", 10), ("paras", 5),
        ],
        "min_lvl": 9,
        "max_lvl": 14,
        "requires": [("route_1", 8), ("route_2", 5)],
    },

    "route_4": {
        "route name": "Route 4",
        "possible_pokemon": [
            ("magikarp", 30), ("psyduck", 25), ("poliwag", 25), ("krabby", 15), ("slowpoke", 5),
        ],
        "min_lvl": 12,
        "max_lvl": 18,
        "requires": [("route_2", 10), ("route_3", 5)],
    },

    "route_5": {
        "route name": "Route 5",
        "possible_pokemon": [
            ("sandshrew", 25), ("mankey", 25), ("growlithe", 20), ("vulpix", 20), ("ponyta", 10),
        ],
        "min_lvl": 16,
        "max_lvl": 24,
        "requires": [("route_3", 10), ("route_4", 8)],
    },

    "route_6": {
        "route name": "Route 6",
        "possible_pokemon": [
            ("gastly", 45), ("haunter", 25), ("cubone", 20), ("drowzee", 10),
        ],
        "min_lvl": 20,
        "max_lvl": 28,
        "requires": [("route_4", 10), ("route_5", 8)],
    },

    "route_7": {
        "route name": "Route 7",
        "possible_pokemon": [
            ("magnemite", 30), ("voltorb", 30), ("pikachu", 15), ("magneton", 20), ("electabuzz", 5),
        ],
        "min_lvl": 24,
        "max_lvl": 34,
        "requires": [("route_5", 12), ("route_6", 8)],
    },

    "route_8": {
        "route name": "Route 8",
        "possible_pokemon": [
            ("exeggcute", 25), ("rhyhorn", 20), ("tauros", 15), ("scyther", 10),
            ("pinsir", 10), ("chansey", 10), ("kangaskhan", 10),
        ],
        "min_lvl": 28,
        "max_lvl": 38,
        "requires": [("route_6", 12), ("route_7", 8)],
    },

    "route_9": {
        "route name": "Route 9 ",
        "possible_pokemon": [
            ("magmar", 25), ("ponyta", 20), ("rapidash", 15), ("charmeleon", 15),
            ("ninetales", 15), ("arcanine", 10),
        ],
        "min_lvl": 36,
        "max_lvl": 48,
        "requires": [("route_7", 15), ("route_8", 10)],
    },

    "route_10": {
        "route name": "Route 10",
        "possible_pokemon": [
            ("dratini", 40), ("dragonair", 25), ("gyarados", 25), ("dragonite", 10),
        ],
        "min_lvl": 45,
        "max_lvl": 60,
        "requires": [("route_8", 15), ("route_9", 15)],
    },

    "route_11": {
        "route name": "Route 11",
        "possible_pokemon": [
            ("golem", 25), ("machamp", 20), ("rhydon", 20), ("onix", 20), ("graveler", 15),
        ],
        "min_lvl": 55,
        "max_lvl": 75,
        "requires": [("route_9", 20), ("route_10", 15)],
    },

    "route_12": {
        "route name": "Route 12",
        "possible_pokemon": [
            ("snorlax", 25), ("lapras", 20), ("gyarados", 20),
            ("aerodactyl", 15), ("dragonite", 15), ("alakazam", 5),
        ],
        "min_lvl": 70,
        "max_lvl": 100,
        "requires": [("route_10", 20), ("route_11", 20)],
    },

    # testing, kan slettes
    "route_100": {
        "route name": "Route 100",
        "possible_pokemon": [("dragonite", 50), ("dratini", 10)],
        "min_lvl": 50,
        "max_lvl": 100,
        "requires": [("route_1", 20)],
    },
}

def is_unlocked(route_key: str, player: Player):
    """True hvis du har oppnådd alle requirements for denne routen"""
    for required_route, needed_wins in routes[route_key]["requires"]:
        if player.get_route_wins(required_route) < needed_wins:
            return False
    return True


def missing_requirements(route_key: str, player: Player) -> list[str]:
    """
    Lager en tekst for hver route du mangler wins på

    Args:
        route_key (str): Hviken route du sjekker
        player (Player): Deg T_T
    """
    missing = []
    for required_route, needed_wins in routes[route_key]["requires"]:
        has = player.get_route_wins(required_route)
        if has < needed_wins:
            name = routes[route_key]["route name"]
            missing.append(f"{has}/{needed_wins} wins på {required_route}")
    return missing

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
        
        #åpne routes
        unlocked_routes = [key for key in routes if is_unlocked(key, player)]
        #låste routes
        locked_routes = [key for key in routes if key not in unlocked_routes]
        
        #viser bare neste route
        print(f"NESTE: {routes[locked_routes[0]]['route name']}: {missing_requirements(locked_routes[0], player)}")
        print("")
        
        #Viser alle requirements for manglende routes
        # for key in locked_routes:
        #     print(f"{routes[key]["route name"]}: {missing_requirements(key, player)}")
        
        #Liste av alle wins du har på hver unlocked route
        info = [f"| Wins: {player.get_route_wins(route)}" for route in unlocked_routes]
        
        route = ask_player_choice(options=unlocked_routes, can_go_back=True, prompt="hvilken route?: ", extra_info=info)
        if route.lower() == go_back_return:
            break
        
        wild_pokemon = make_wild_pokemon(routes[route])
        available_pokemon = player.get_available_pokemon()
        if available_pokemon == []:
            print(f"Du har ikke noen pokemon å kjempe med.\nDra til pokecenter for å helbrede dine pokemon")
            time.sleep(sleep_time * 2)
            break
        else:
            your_pokemon = available_pokemon[0]
        
        result = pokemon_battle(your_pokemon, wild_pokemon, player)
        if result in (Battle_Results["WON"], Battle_Results["CAUGHT"]):
            player.add_route_win(route)
        if result in (Battle_Results["LOST"]):
            break
        
    

def go_to_pokecenter(player: Player):
    print("Alle dine pokemon er helbredet")
    for pokemon in player.team:
        pokemon.revive_to_max()
    time.sleep(sleep_time)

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