from move_class import Move
from pokemon_class import Pokemon
from player_class import Player
from move_bank import *
from battle import pokemon_battle
from pokemon_maker import make_pokemon
from inputs import ask_for_pokemon

p1 = make_pokemon("Dachsbun")
p2 = make_pokemon("kingambit")

enemy_pokemon = make_pokemon("eternatus")

p = Player("john")

p.team.append(p1)
p.team.append(p2)

pokemon_battle(p.team[0], enemy_pokemon, p)