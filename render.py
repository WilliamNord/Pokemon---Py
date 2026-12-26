import os
import time
from elements import effectiveness_tekst, all_elements
from pokemon_class import Pokemon
from move_class import Move
from settings import sleep_time

def clear_screen():
    #Burde funke på både Mac og Windows
    os.system("cls" if os.name == "nt" else "clear")

def get_hp_bar(pokemon: Pokemon, hp: int | None = None, bar_length: int=20):
    if hp is None:
        hp = pokemon.hp
    
    hp_ratio = hp / pokemon.max_hp
    filled = round(hp_ratio * bar_length)
    empty = bar_length - filled

    return "|" + "█" * filled + "_" * empty + "|"

def type_tag(element):
    short_name = all_elements[element]["short_name"]
    kode = all_elements[element]["color"]
    return f"[\033[38;5;{kode}m{short_name}\033[0m]"

def battle_text(results):
    if results == None:
        return []

    attacker_name = results["attacker_name"]
    defender_name = results["defender_name"]
    move_name = results["move_name"]
    effectiveness = results["effectiveness"]
    critical = results["critical"]
    damage = results["damage"]

    text_list = []

    text_list.append(
        f"{attacker_name} brukte {move_name}"
    )
    if results["move_hit"] == False:
        text_list.append(f"{results['move_name']} bommet!")
        return text_list

    effectiveness_text = effectiveness_tekst(effectiveness)

    if effectiveness_text:
        text_list.append(f"{move_name} {effectiveness_text}")

    if critical:
        text_list.append("critical hit!")

    text_list.append(
        f"{defender_name} tok {damage} damage"
    )

    return text_list

def draw_hp_bars(your_pokemon: Pokemon, enemy_pokemon: Pokemon, your_hp, enemy_hp):
    your_elements = type_tag(your_pokemon.element_1)
    if your_pokemon.element_2 in all_elements:
        your_elements += type_tag(your_pokemon.element_2)

    enemy_elements = type_tag(enemy_pokemon.element_1)
    if enemy_pokemon.element_2 in all_elements:
        enemy_elements += type_tag(enemy_pokemon.element_2)
        
    
    print(f"Battle: {your_pokemon.name} vs {enemy_pokemon.name}")
    print()

    print(f"{your_pokemon.name} {your_elements} (L:{your_pokemon.level}): {get_hp_bar(your_pokemon, your_hp)} {your_hp}/{your_pokemon.max_hp} HP")
    print()

    print(f"{enemy_pokemon.name} {enemy_elements} (L:{enemy_pokemon.level}): {get_hp_bar(enemy_pokemon, enemy_hp)} {enemy_hp}/{enemy_pokemon.max_hp} HP")
    print()


def render_battle(your_pokemon: Pokemon, enemy_pokemon: Pokemon, results=None):
    """
    Viser den nåværende statusen i en Pokémon-kamp.

    Funksjonen tømmer skjermen og viser navn, HP og HP-bar for både
    spillerens og motstanderens Pokémon. Hvis det er oppgitt en melding,
    vises denne under HP for å informere om hva som skjedde.
    """
    your_hp = your_pokemon.hp
    enemy_hp = enemy_pokemon.hp
    
    if results == None:
        clear_screen()
        
        draw_hp_bars(your_pokemon, enemy_pokemon, your_hp, enemy_hp)
        return
    
    else:
        text_list = battle_text(results)
        old_text = []
        
        # Viser én ny melding om gangen
        for index, text in enumerate(text_list):
            old_text.append(text)
            is_last = index == len(text_list) - 1
            
            your_hp = your_pokemon.hp
            enemy_hp = enemy_pokemon.hp
            
            # her prøver jeg å oppdatere HP bare når "tok damage" teksten vises
            if not is_last:
                if results["defender_name"] == your_pokemon.name:
                    your_hp = results["defender_hp_before_hit"]
                
                elif results["defender_name"] == enemy_pokemon.name:
                    enemy_hp = results["defender_hp_before_hit"]
            else:
                your_hp = your_pokemon.hp
                enemy_hp = enemy_pokemon.hp
                    
            clear_screen()

            draw_hp_bars(your_pokemon, enemy_pokemon, your_hp, enemy_hp)

            for message in old_text:
                print(message)

            time.sleep(sleep_time)
        
