from pokeball_class import pokeball, greatball, ultraball
from pokemon_class import Pokemon

class Player():
    """
    Dette er spilleren
    """
    def __init__(self, name: str):
        self.name = name
        
        self.team = []
        self.pc = []
        
        self.pokeballs = {
            "pokeball": {
                "pokeball_type": pokeball, 
                "amount": 0
                },
            "greatball": {
                "pokeball_type": greatball, 
                "amount": 0
                },
            "ultraball": {
                "pokeball_type": ultraball,
                "amount": 0
                },
        }
        
        self.route_wins = {}
    
    def add_route_win(self, route_key: str):
        #Hvis route_key ikke er i route_wins default til 0
        #set route_wins[route_key] til den nye verdien
        self.route_wins[route_key] = self.route_wins.get(route_key, 0) + 1
    
    def get_route_wins(self, route_key: str) -> int:
        # Henter hvor mange wins spilleren har på en viss route
        return self.route_wins.get(route_key, 0)
    
    def has_pokeballs(self) -> bool:
        # True hvis minst én av pokeballs har amout over 0
        # Denne funksjonen bruker jeg til å bestemme om spilleren får lov til å prøve å fange en pokemon
        return any(info["amount"] > 0 for info in self.pokeballs.values)
    
    def use_pokeball(self, pokeball_type: str):
        """Bruker opp en pokeball

        Args:
            pokeball_type (str): Hvilken pokeball type du bruker
        """
        if self.pokeballs[pokeball_type]["amount"] > 0:
            self.pokeballs[pokeball_type]["amount"] -= 1

    def add_pokeballs(self, pokeball_type: str, amount: int):
        """Legger til en mengde pokeballer til inventory

        Args:
            pokeball_type (str): Hvilken pokeball type som skal legges til
            amount (int): Antallet pokeballer som skal legge til
        """
        if pokeball_type in self.pokeballs:
            self.pokeballs[pokeball_type]["amount"] += amount
    
    def remove_pokeballs(self, pokeball_type: str, amount: int = 1):
        """Tar vekk en mengde pokeballer fra inventory.

        Args:
            pokeball_type (str): Hvilken pokeball type som skal slettes
            amount (int, optional): Hvor mange baller som skal slettes. Defaults to 1.
        """
        if pokeball_type in self.pokeballs:
            if self.pokeballs[pokeball_type]["amount"] >= amount:
                self.pokeballs[pokeball_type]["amount"] -= amount
            else:
                self.pokeballs[pokeball_type]["amount"] = 0
    
        
    def add_pokemon(self, pokemon: object) -> str:
        """
        Legger til en pokemon til laget ditt hvis du har plass eller til PC-en hvis du ikke har plass

        Args:
            pokemon (object): Pokemonen som skal legges til på laget

        Returns:
            str: Settning om hvor pokemonen har blitt plassert
        """
        if len(self.team) < 6:
            self.team.append(pokemon)
            return f"{pokemon.name} er nå på laget ditt"
        else:
            self.pc.append(pokemon)
            return f"{pokemon.name} ble sendt til din pc"
        
    def get_available_pokemon(self, current_pokemon: Pokemon = None) -> list[object]:
        """
        Henter alle pokemon i laget ditt som har muligheten til å sendes ut i kampen.

        Args:
            current_pokemon (Pokemon, optional): Den pokemonen som allerede er i kampen, hvis det er en. Defaults to None.

        Returns:
            list[object]: En liste med alle pokemon som kan byttes inn i kampen.
        """
        remaining_pokemon = []
        for pokemon in self.team:
            if pokemon.is_fainted() == False and pokemon != current_pokemon:
                remaining_pokemon.append(pokemon)
        return remaining_pokemon
    
    
    def get_available_pokeballs(self) -> list[object]:
        """
        Denne funksjonen sjekker om du har minst én av pokeball-typene og returnerer en liste med de du har og hvor mange du har

        Returns:
            list[object]: Liste av alle type pokeballer du har og hvor mange av hver
        """
        pokeball_list = []
        for ball, info in self.pokeballs.items():
            if info["amount"] > 0:
                pokeball_list.append((info["pokeball_type"], info["amount"]))
        return pokeball_list