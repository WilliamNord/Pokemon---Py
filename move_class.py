class Move():
    """
    Dette er klassen for de ulike moves som pokemon kan bruke
    
    Denne klassen har ingen metoder og bare holder på informasjon som bruker til å kalkulere resultater i en kamp
    """
    def __init__(self, name: str , element: str, dmg_category: str, power: int, accuracy: int|None, priority: int):
        self.name = name
        self.element = element
        self.dmg_category = dmg_category
        self.power = power
        self.accuracy = accuracy
        self.priority = priority