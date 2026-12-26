import random
import requests
import time
from pokemon_maker import get_api_data, get_stat
from pokemon_class import Pokemon
from render import clear_screen, sleep_time


def is_level_only(details):
    #Hvis evolusjonen ikke kommer fra level up eller ikke har en level requirement, returner false
    if details["trigger"]["name"] != "level-up" or details.get("min_level") is None:
        return False
    
    #Tar bort alle evolusjoner som trenger level-up OG noe annent som items eller tid på dagen
    # other = ["item", "held_item", "gender", "min_happiness", "time_of_day",
    #     "known_move", "relative_physical_stats", "party_type",
    #     "needs_overworld_rain", "turn_upside_down"]
    # return all(details.get(key) in (None, "", False) for key in other)
    
    return True

def find_node(node, species_name):
    """ 
    Chain starter alltid med første pokemon i linjen. For å finne pokemonen jeg faktisk til sjekke
    må jeg gå ned i linjen til jeg finner riktig pokemon.
    
    Eks: (Charmelion) -> Charmander -> <Charmelion> -> Charizard
    """
    if node["species"]["name"] == species_name:
        return node
    
    #Spørr neste pokemon i linjen
    for evo in node["evolves_to"]:
        found = find_node(evo, species_name)
        if found:
            return found
    
    #fant ikke pokemonen i denne linjen.
    return None



def find_next_evolution(pokemon: Pokemon):
    chain = get_api_data(pokemon.evolution_url)["chain"]
    node = find_node(chain, pokemon.species_name)
    
    #Find node fant ingen
    if node is None:
        return None
    
    options = []
    
    for child in node["evolves_to"]:
        for details in child["evolution_details"]:
            if is_level_only(details) and pokemon.level >= details["min_level"]:
                "appender navnet til neste pokemon"
                options.append(child["species"]["name"])
                break
    
    #Noen pokemon har flere greiner de kan utlvikle seg til.
    #Jeg har ikke implementert nok til å faktisk kunne la spilleren velge hvilken de vil ha, så jeg velger en tilfeldig en
    if options:
        return random.choice(options)
    else:
        return None
    

def try_evolve(pokemon: Pokemon):
    try:
        new_name = find_next_evolution(pokemon)
        if new_name is None:
            return
        data = get_api_data(f"pokemon/{new_name}")
    except requests.exceptions.RequestException:
        print("Error i henting av evolusjonsdata")
        return

    #liste med typene/elementene
    types = [type["type"]["name"] for type in data["types"]]
    if len(types) == 1:
        #Hvis det bare er én type, legg "None" som sekundær type
        types.append("None")
    
    
    stats = data["stats"]
    base_stats = {
        "hp": get_stat(stats, "hp"),
        "attack": get_stat(stats, "attack"),
        "defence": get_stat(stats, "defense"),
        "sp_attack": get_stat(stats, "special-attack"),
        "sp_defence": get_stat(stats, "special-defense"),
        "speed": get_stat(stats, "speed"),
    }
    
    
    old_name = pokemon.name
    
    
    clear_screen()
    print(f"{old_name} er kan utvilke seg til {new_name}\n")
    time.sleep(sleep_time)
    answer = False
    while answer == False:
        answer == True
        answer = input(f"har du lyst til å utvikle {old_name} til {new_name}? Y/N: ")
        clear_screen()
        if answer.strip().lower() == "y":
            pokemon.evolve(new_name, types, base_stats, data["base_experience"] or 50)
            print(f"{old_name} har utviklet seg til {new_name}")
            time.sleep(sleep_time)
        elif answer.strip().lower() == "n":
            print(f"{old_name} har ikke utviklet seg")
            time.sleep(sleep_time)
        else:
            answer == False
            print(f"Du må skrive enten Y eller N")
            time.sleep(sleep_time / 2)
            
    
    
        
    #Jeg må legge til at spilleren kan velge om de har lyst til å utvikle pokemonen sin eller ikke. 


# def ask_for_evolution():
#     clear_screen()
#     print(f"{old_name} har utviklet seg til {new_name}")
    


# tre = {"species": {"name": "a"}, "evolves_to": [
#     {"species": {"name": "b"}, "evolves_to": []},
#     {"species": {"name": "c"}, "evolves_to": [
#         {"species": {"name": "d"}, "evolves_to": []},
#     ]},
# ]}

# print(find_node(tre, "c"))



