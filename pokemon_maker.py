import requests

from pokemon_class import Pokemon
from move_class import Move
from functools import lru_cache
from render import clear_screen

POKEAPI_URL = "https://pokeapi.co/api/v2"

#Cache som forhindrer samme unødvendige kall til pokeapi for samme pokemon (least reacently used)
@lru_cache(maxsize=128)
def get_api_data(endpoint: str):
    """Hente data om en pokemon eller move fra pokeAPI

    Args:
        endpoint (str): navnet på pokemonen eller movet du vil hente data om.

    Returns:
        Data (Response): Dataen som pokeAPI sendte
    """
    clear_screen()
    print(f"Henter {endpoint}")
    
    #hvis du sender en hel URL
    if endpoint.startswith("https://"):
        url = endpoint
    #Hvis du bare sende endepunktet
    else:
        url = f"{POKEAPI_URL}/{endpoint}"
    
    response = requests.get(url, timeout = 10)

    response.raise_for_status()
    return response.json()


def get_stat(stats, stat_name):
    for stat in stats:
        if stat["stat"]["name"] == stat_name:
            return stat["base_stat"]

    raise ValueError(f"Fant ikke stat '{stat_name}'")

#versjoner i rekkefølge av nyeste til eldste, generert av KI.
VERSION_GROUP_PRIORITY = [
    "scarlet-violet", "sword-shield",
    "ultra-sun-ultra-moon", "sun-moon",
    "omega-ruby-alpha-sapphire", "x-y",
    "black-2-white-2", "black-white",
    "heartgold-soulsilver", "platinum", "diamond-pearl",
    "firered-leafgreen", "emerald", "ruby-sapphire",
    "crystal", "gold-silver", "yellow", "red-blue",
]

def get_latest_version(data: dict):
    """
    Returnerer den nyeste versjonen (version group) pokemonen har level-up moves i.

    Hvis pokemonen ikke finnes i det nyeste spillet, returneres den siste versjonen
    den faktisk var med i. Returnerer None hvis den ikke har level-up data i noen versjon.
    """
    possible_versions = set()
    
    for move in data["moves"]:
        for details in move["version_group_details"]:
            if details["move_learn_method"]["name"] == "level-up":
                possible_versions.add(details["version_group"]["name"])
    
    for version in VERSION_GROUP_PRIORITY:
        if version in possible_versions:
            return version
    
    return None

def get_evolution_chain(pokemon: str):
    #Midlertidig prøving på evolusjon
    evo_data = get_api_data("/evolution-chain/{pokemon}")
    evolves_to = evo_data["chain"][evolves_to]

def get_moves_available_for_lvl(data, level: int):
    """ 
    Denne funksjonen returnerer alle moves som en pokemon kan lære, sortert i kategorier \n
    kategoriene er moves som læres fra level-up og moves som læres med en machine (TMs/HMs)
    """
    moves_from_machine = set()
    moves_from_level_up = set()
    
    version_group_selected = get_latest_version(data)
    
    for move_entry in data["moves"]:
        move_name = move_entry["move"]["name"]
        
        for details in move_entry["version_group_details"]:
            if details["version_group"]["name"] != version_group_selected:
                continue

            if details["level_learned_at"] <= level:
                method = details["move_learn_method"]["name"]
                
                if method == "level-up":
                    moves_from_level_up.add((move_name, details["level_learned_at"]))
                elif method == "machine":
                    moves_from_machine.add((move_name, details["level_learned_at"]))
    
    #sorter etter level_learned_at slik at moves som er lært tidlig kommer først
    moves_from_level_up = sorted(moves_from_level_up, key=lambda x: x[1])
    
    return list(moves_from_level_up), list(moves_from_machine)
                

def get_first_moves_in_range(data: dict, limit=4):
    """Henter navnene på de første move-ene Pokémonen kan lære.
    Dette er bare en enkel løsning foreløpig.

    Args:
        data (_type_): _description_
        limit (int, optional): _description_. Defaults to 4.

    Returns:
        _type_: _description_
    """
    move_names = []

    for move_data in data["moves"]:
        move_name = move_data["move"]["name"]
        move_names.append(move_name)

        if len(move_names) >= limit:
            break

    return move_names


def make_move(move_name: str) -> object:
    """
    Henter ett move fra PokéAPI og lager et Move-objekt.
    """
    data = get_api_data(f"move/{move_name}")

    return Move(
        name = data["name"],
        element = data["type"]["name"],
        power = data["power"] or 0,
        dmg_category = data["damage_class"]["name"],
        accuracy = data["accuracy"] or None,
        priority = data["priority"]
    )


def make_pokemon(pokemon_name: str, move_names: list[str]|None = None, level: int = 100) -> object:
    """Denne funksjonen henter informasjon fra pokeAPI og bruker det til å returnere et pokemon objekt

    Args:
        pokemon_name (str): Navnet på pokemonen du vil lage.
        
        move_names (list[str] | None, optional): Moves som du har lyst til å gi til pokemonen.
        Dette gjeder for absolutt alle moves, også de som pokemonen aldri kan lære selv.
        Ut av 4 mulige move-slots vil alle som ikke er oppgitt, bli laget av programmet. Defaults to None.
        
        level (int, optional): Hvilket level du har lyst til at pokemonen skal være.
        Dette påvirker hvilke moves den får av programmet. Defaults to 100.

    Returns:
        pokemon (Pokemon): Et pokemon objekt med dataen fra pokeAPI
    """
    
    pokemon_name = pokemon_name.strip().lower()
    
    data = get_api_data(f"pokemon/{pokemon_name}")
    species_name = data["species"]["name"]
    species_data = get_api_data(f"pokemon-species/{species_name}")
    

    stats = data["stats"]
    
    #Henter pokemonens elementer, kan være én eller to stykker
    element_1 = data["types"][0]["type"]["name"]
    if len(data["types"]) > 1:
        element_2 = data["types"][1]["type"]["name"]
    else:
        element_2 = "None"

    name = data["name"]
    hp = get_stat(stats, "hp")
    attack = get_stat(stats, "attack")
    defence = get_stat(stats, "defense")
    sp_attack = get_stat(stats, "special-attack")
    sp_defence = get_stat(stats, "special-defense")
    speed = get_stat(stats, "speed")
    growth_rate = species_data["growth_rate"]["name"]
    base_exp = data["base_experience"] or 50 
    catch_rate = species_data["capture_rate"]
    
    level = max(1, min(100, level))

    move_names = list(move_names) if move_names else []

    #Hvis ikke alle 4 move-slots er oppgitt, vil programmet finne antall moves slik at alle 4 er fyllt
    if len(move_names) < 4:
        #vil bare finne level-up moves
        level_up_moves, _ = get_moves_available_for_lvl(data, level)

        for move_name, _ in reversed(level_up_moves):
            if len(move_names) >= 4:
                break
            if move_name not in move_names:
                move_names.append(move_name)

    #Hvis ingen moves ble funnet får pokemonen struggle
    #i ekte pokemon spill får en pokemon struggle hvis den ikke har andre moves den kan bruke
    if not move_names:
        move_names = ["struggle"]

    moves = []

    for move_name in move_names:
        move = make_move(move_name)
        moves.append(move)
        
    #sender tilbake et pokemon objekt med dataen som var hentet fra pokeAPI
    return Pokemon(
        name = name,
        element_1 = element_1,
        element_2 = element_2,
        hp = hp,
        defence = defence,
        attack = attack,
        sp_attack = sp_attack,
        sp_defence = sp_defence,
        speed = speed,
        growth_rate = growth_rate,
        base_exp = base_exp,
        catch_rate = catch_rate,
        moves = moves,
        level = level,
    )
    
    
def does_pokemon_exist(pokemon_name: str):
    """
    Sjekker om Pokémon-navnet finnes i PokéAPI.

    True  hvis Pokémonen ble funnet \n
    False hvis Pokémonen ikke ble funnet
    """

    pokemon_name = pokemon_name.strip().lower()
    endpoint = f"pokemon/{pokemon_name}"

    try:
        get_api_data(endpoint)
        return True
    
    except requests.exceptions.HTTPError as error:
        if error.response.status_code == 404:
            return False

        print("Det oppstod en feil.")
        print(error)
        return False
    