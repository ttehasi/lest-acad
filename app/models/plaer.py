from app.models.weapon import Club, Dagger, Sword

MAPPING_HP = {"varvar": 6, "voin": 5, "razboi": 4}

MAPPING_WEAPON = {"varvar": Club, "voin": Sword, "razboi": Dagger}


MAPPING_IMG = {
    "varvar": "https://media.tenor.com/9TrqM7CwDgcAAAAM/grunt-warcraft3.gif",
    "voin": "https://media.tenor.com/dHwhM9VJCvMAAAAM/footman-warcraft3.gif",
    "razboi": "https://media.tenor.com/EIEQTkUvM5kAAAAM/medivh-warcraft3.gif",
}


MAPPING_BONUS = {}


class Plaer:
    def __init__(self, pers_class: str, power: int, agility: int, stamina: int, enemy):
        self.pers_class = pers_class
        self.power = power
        self.name = "Персонаж"
        self.agility = agility
        self.stamina = stamina
        self.level = 1
        self.helth = (MAPPING_HP.get(self.pers_class) * self.level) + (self.level * self.stamina)
        self.weapon = MAPPING_WEAPON.get(self.pers_class)()
        self.img = MAPPING_IMG.get(self.pers_class)
        self.damage = self.power + self.weapon.damage
        self.enemy = enemy
        self.hod = 0

    def __str__(self):
        return self.name
