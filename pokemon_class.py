import math
from move_bank import struggle
from growth_rates import exp_for_level

#Klassen for pokemon objekter
class Pokemon:
    def __init__(self, name: str, element_1: str, element_2: str, hp: int, attack: int, defence: int, sp_attack: int, sp_defence: int, speed: int, growth_rate: int, base_exp: int, catch_rate: int , moves:list = None, level: int = 100, fainted = False):
        self.name = name
        self.element_1 = element_1
        self.element_2 = element_2
        self.elements = [element_1, element_2]
        self.base_stats = {
                "hp": hp,
                "attack": attack,
                "defence": defence,
                "sp_attack": sp_attack,
                "sp_defence": sp_defence,
                "speed": speed,
            }
        
        self.level = level
        self.exp = exp_for_level(growth_rate, level)
        self.growth_rate = growth_rate
        self.base_exp = base_exp
        self.catch_rate = catch_rate
        
        if moves is None:
            self.moves = [struggle]
        else:
            self.moves = moves
            
        self.fainted = False
        
        #individual values
        #skal genereres ved laging av pokemon
        self.IVs = {
            "hp": 0,
            "attack": 0,
            "defence": 0,
            "sp_attack": 0,
            "sp_defence": 0,
            "speed": 0,
        }
        
        #effort values
        #økes via spilling
        self.EVs = {
            "hp": 0,
            "attack": 0,
            "defence": 0,
            "sp_attack": 0,
            "sp_defence": 0,
            "speed": 0,
        }
        
        self.calculate_all_stats()
        self.hp = self.max_hp

    def exp_yield(self):
        return int(self.base_exp * self.level / 7)
        
    def exp_for_next_level(self) -> int:
        if self.level >= 100:
            return 0
        return exp_for_level(self.growth_rate, self.level +1) - self.exp
    
    def gain_exp(self, amount: int) -> str:
        """ 
        Denne funksjonen legger til en mengde exp til totalen som sjekker om pokemonen har nok til levele opp.
        Funksjonen returnerer det gamle og det nye levelet
        """
        # kanskje slette
        # if self.level >= 100:
        #     return ""

        self.exp += amount
        old_level = self.level
        
        while self.level < 100 and self.exp >= exp_for_level(self.growth_rate, self.level +1):
            self.level_up()

        if self.level != old_level:
            return f"{self.name} gikk fra lvl {old_level} -> {self.level}"
        else:
            return f"{self.name} fikk {amount} xp, og har totalt {self.exp} exp"
        
    
    # def evolve(self, evolution_name: str):
    #     data = get_api_data(f"/pokemon{evolution_name}")

    #     self.name = data["name"]
        
    #     self.element_1 = data["types"][0]["type"]["name"]
        
    #     if len(data["types"]) > 1:
    #         self.element_2 = data["types"][1]["type"]["name"]
    #     else:
    #         self.element_2 = None
        
    #     self.hp = get_stat(data["stats"], "hp")
    #     self.attack = get_stat(data["stats"], "attack")
    #     self.defence = get_stat(data["stats"], "defense")
    #     self.sp_attack = get_stat(data["stats"], "special-attack")
    #     self.sp_defence = get_stat(data["stats"], "special-defense")
    #     self.speed = get_stat(data["stats"], "speed")
            
    #HP kalkuleres litt annerledes enn alle andre stats
    def calculate_stat(self, stat_name: str):
        base_stat = self.base_stats[stat_name]
        EVs = self.EVs[stat_name]
        IVs = self.IVs[stat_name]
        
        match stat_name:
            case "hp":
                return math.floor(((2 * base_stat + IVs + math.floor(EVs / 4)) * self.level) / 100) + self.level + 10
            case _:
                return math.floor(((2 * base_stat + IVs + math.floor(EVs / 4)) * self.level) / 100) + 5
    
    def calculate_all_stats(self):
        """
        denne funksjonen kalkulerer alle stats til en pokemon.
        """
        self.max_hp = self.calculate_stat("hp")
        self.attack = self.calculate_stat("attack")
        self.defence = self.calculate_stat("defence")
        self.sp_attack = self.calculate_stat("sp_attack")
        self.sp_defence = self.calculate_stat("sp_defence")
        self.speed = self.calculate_stat("speed")
    
    def level_up(self):
        old_max_hp = self.max_hp
        self.level += 1
        self.calculate_all_stats()
        self.hp = int((self.hp / old_max_hp) * self.max_hp)
    
    def talk(self):
        print(f"jeg er {self.name}")
        print(f"jeg har {self.defence} defence og {self.attack} attack")
        
        print("jeg har trekk som:")
        for move in self.moves:
            print(move.name)
    
    def take_damage(self, incoming_damage: int) -> None:
        self.hp -= int(incoming_damage)
        if self.hp <= 0:
            self.hp = 0
            self.fainted = True
    
    def revive_to_max(self):
        self.fainted = False
        self.hp = self.max_hp
    
    def is_fainted(self):
        if self.hp <= 0:
            self.fainted = True
            return True
        else:
            return False
    
    