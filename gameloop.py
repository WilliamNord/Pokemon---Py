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
        ],
        "min_lvl": 2,
        "max_lvl": 4,
        "requires": [],
    },
    
    "route_2": {
        "route name": "Route 2",
        "possible_pokemon": [
            ("pidgey", 25), ("rattata", 25), ("oddish", 20),
            ("bellsprout", 20), ("caterpie", 10),
        ],
        "min_lvl": 5,
        "max_lvl": 9,
        "requires": [("route_1", 5)], #trenger 5 wins på route 1
    },
    
    "route_3": {
        "route name": "Route 3",
        "possible_pokemon": [("zubat", 40), ("geodude", 40), ("machop", 20)],
        "min_lvl": 9,
        "max_lvl": 14,
        "requires": [("route_1", 8), ("route_2", 5)], #har 2!!!! requirements
    },
    
    "route_100": {
        "route name": "Route 100",
        "possible_pokemon": [
            ("dragonite", 50),
            ("dratini", 10),
        ],
        "min_lvl": 50,
        "max_lvl": 100,
        "requires": [("route_1", 20)],
    }
        
}

def is_unlocked(route_key: str, player: Player):
    """
    True hvis du har oppnådd alle requirements for denne routen
    """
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
        
        for key in locked_routes:
            print(f"{routes[key]["route name"]}: {missing_requirements(key, player)}")
        
        info = [f"| Wins: {player.get_route_wins(route)}" for route in unlocked_routes]
        
        route = ask_player_choice(options=unlocked_routes, can_go_back=True, prompt="hvilken route?: ", extra_info=info)
        if route.lower() == go_back_return:
            break
        
        wild_pokemon = make_wild_pokemon(routes[route])
        available_pokemon = player.get_available_pokemon()
        if available_pokemon == []:
            print(f"Du har ikke noen pokemon å kjempe, med.\nDra til pokecenter for å helbrede dine pokemon")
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