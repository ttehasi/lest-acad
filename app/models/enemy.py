from app.models.weapon import Axe, Club, Dagger, LegendSword, Spear, Sword


class Goblin:
    hod = 0

    def __init__(self):
        self.img = "https://media.tenor.com/IqBKbM4QSF0AAAAM/headhunter-warcraft3.gif"
        self.name = "Гоблин"
        self.helth = 5
        self.weapon_damage = 2
        self.power = 1
        self.agility = 1
        self.stamina = 1
        self.damage = self.power + self.weapon_damage
        self.after_win = Dagger()

    def __str__(self):
        return self.name


class Skeleton(Goblin):
    def __init__(self):
        self.img = "https://media.tenor.com/nWtb3hA3ZXwAAAA1/razedlichtest-lich-warcraft-3.webp"
        self.name = "Скелет"
        self.helth = 10
        self.weapon_damage = 2
        self.power = 2
        self.agility = 2
        self.stamina = 1
        self.damage = self.power + self.weapon_damage
        self.after_win = Club()


class Slime(Goblin):
    def __init__(self):
        self.img = "https://media.tenor.com/zl_8mpjjZHEAAAAM/water-elemental-elemental.gif"
        self.name = "Слайм"
        self.helth = 8
        self.weapon_damage = 1
        self.power = 3
        self.agility = 1
        self.stamina = 2
        self.damage = self.power + self.weapon_damage
        self.after_win = Spear()


class Ghost(Goblin):
    def __init__(self):
        self.img = "https://media.tenor.com/FFDtMM-Q4hsAAAAM/shade-ghost.gif"
        self.name = "Призрак"
        self.helth = 6
        self.weapon_damage = 3
        self.power = 1
        self.agility = 3
        self.stamina = 1
        self.damage = self.power + self.weapon_damage
        self.after_win = Sword()


class Golem(Goblin):
    def __init__(self):
        self.img = "https://media.tenor.com/9watuGNizSUAAAAM/mountain-giant-warcraft3.gif"
        self.name = "Голем"
        self.helth = 10
        self.weapon_damage = 1
        self.power = 3
        self.agility = 1
        self.stamina = 3
        self.damage = self.power + self.weapon_damage
        self.after_win = Axe()


class Dragon(Goblin):
    def __init__(self):
        self.img = "https://media.tenor.com/__703Hvz9yYAAAAM/red-dragons-warcraft3.gif0"
        self.name = "Дракон"
        self.helth = 20
        self.weapon_damage = 4
        self.power = 3
        self.agility = 3
        self.stamina = 3
        self.damage = self.power + self.weapon_damage
        self.after_win = LegendSword()
