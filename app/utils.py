import random

from app.models.enemy import Dragon, Ghost, Goblin, Golem, Skeleton, Slime
from app.models.plaer import Plaer

MAPPING = {
    0: Goblin,
    1: Skeleton,
    2: Slime,
    3: Ghost,
    4: Golem,
    5: Dragon,
}


def make_plaer(select):
    plaer = Plaer(
        pers_class=select,
        power=random.randint(1, 3),
        agility=random.randint(1, 3),
        stamina=random.randint(1, 3),
        enemy=MAPPING.get(random.randint(0, 5))(),
    )
    return plaer


def whats_damage(attaker, goal):
    if random.randint(1, (attaker.agility + goal.agility)) <= goal.agility:
        return (0, True)
    damage = attaker.damage
    return (damage, False)


def fight_rounds(plaer=None, enemy=None, attaker=None, goal=None):
    if attaker:
        # attaker = id(attaker[-15:-1])
        # goal = id(goal[-15:-1])

        # import ctypes
        # attaker = ctypes.cast(attaker, ctypes.py_object).value
        # goal = ctypes.cast(goal, ctypes.py_object).value
        damage, is_miss = whats_damage(attaker, goal)
        if is_miss:
            text = f"Атакует {attaker.name}, промах"
            return text, goal, attaker
        text = f"Атакует {attaker.name}, нанося {damage} урона"
        if attaker.name == "Персонаж":
            match attaker.level:
                case 1:
                    if attaker.pers_class == "razboi":
                        damage = (damage + 1) if attaker.agility > goal.agility else damage
                    if attaker.pers_class == "voin":
                        damage = (damage * 2) if attaker.hod == 0 else damage
                    if attaker.pers_class == "varvar":
                        damage = (damage + 2) if attaker.hod < 4 else (damage - 1)
                case 2:
                    if attaker.pers_class == "razboi":
                        damage = (damage + 1) if attaker.agility > goal.agility else damage
                    if attaker.pers_class == "voin":
                        damage = (damage * 2) if attaker.hod == 0 else damage
                    if attaker.pers_class == "varvar":
                        damage = (damage + 2) if attaker.hod < 4 else (damage - 1)
                case 3:
                    if attaker.pers_class == "razboi":
                        damage = (damage + 1) if attaker.agility > goal.agility else damage
                        damage = damage + (attaker.hod - 1)
                    if attaker.pers_class == "voin":
                        damage = (damage * 2) if attaker.hod == 0 else damage
                    if attaker.pers_class == "varvar":
                        damage = (damage + 2) if attaker.hod < 4 else (damage - 1)
        else:
            match attaker.name:
                case "Призрак":
                    damage = (damage + 1) if attaker.agility > goal.agility else damage
                case "Дракон":
                    damage = (damage + 3) if attaker.hod % 3 == 0 else damage
        if goal.name == "Персонаж":
            match goal.level:
                case 2:
                    if goal.pers_class == "voin":
                        damage = (damage - 3) if attaker.power < goal.power else damage
                    if goal.pers_class == "varvar":
                        damage = damage - goal.stamina
                case 3:
                    if goal.pers_class == "voin":
                        damage = (damage - 3) if attaker.power < goal.power else damage
                    if goal.pers_class == "varvar":
                        damage = damage - goal.stamina
        else:
            match goal.name:
                case "Скелет":
                    damage = (damage * 2) if attaker.weapon.type_damage == "Дробящий" else damage
                case "Слайм":
                    damage = (damage - attaker.weapon.damage) if attaker.weapon.type_damage == "Рубящий" else damage
                case "Голем":
                    damage = damage - goal.stamina
        goal.helth -= damage
        goal.helth = 0 if goal.helth <= 0 else goal.helth
        return text, goal, attaker

    attaker = plaer if plaer.agility > enemy.agility else attaker
    goal = plaer if plaer.agility < enemy.agility else goal
    attaker = enemy if enemy.agility > plaer.agility else attaker
    goal = enemy if enemy.agility < plaer.agility else goal
    if not attaker:
        choice = [plaer, enemy]
        attaker = random.choice(choice)
        choice.remove(attaker)
        goal = choice[0]
    damage, is_miss = whats_damage(attaker, goal)
    if is_miss:
        text = f"Атакует {attaker.name}, промах"
        return text, goal, attaker
    if attaker.name == "Персонаж":
        match attaker.level:
            case 1:
                if attaker.pers_class == "razboi":
                    damage = (damage + 1) if attaker.agility > goal.agility else damage
                if attaker.pers_class == "voin":
                    damage = (damage * 2) if attaker.hod == 0 else damage
                if attaker.pers_class == "varvar":
                    damage = (damage + 2) if attaker.hod < 4 else (damage - 1)
            case 2:
                if attaker.pers_class == "razboi":
                    damage = (damage + 1) if attaker.agility > goal.agility else damage
                if attaker.pers_class == "voin":
                    damage = (damage * 2) if attaker.hod == 0 else damage
                if attaker.pers_class == "varvar":
                    damage = (damage + 2) if attaker.hod < 4 else (damage - 1)
            case 3:
                if attaker.pers_class == "razboi":
                    damage = (damage + 1) if attaker.agility > goal.agility else damage
                    damage = damage + (attaker.hod - 1)
                if attaker.pers_class == "voin":
                    damage = (damage * 2) if attaker.hod == 0 else damage
                if attaker.pers_class == "varvar":
                    damage = (damage + 2) if attaker.hod < 4 else (damage - 1)
    else:
        match attaker.name:
            case "Призрак":
                damage = (damage + 1) if attaker.agility > goal.agility else damage
            case "Дракон":
                damage = (damage + 3) if attaker.hod % 3 == 0 else damage
    if goal.name == "Персонаж":
        match goal.level:
            case 2:
                if goal.pers_class == "voin":
                    damage = (damage - 3) if attaker.power < goal.power else damage
                if goal.pers_class == "varvar":
                    damage = damage - goal.stamina
            case 3:
                if goal.pers_class == "voin":
                    damage = (damage - 3) if attaker.power < goal.power else damage
                if goal.pers_class == "varvar":
                    damage = damage - goal.stamina
    else:
        match goal.name:
            case "Скелет":
                damage = (damage * 2) if attaker.weapon.type_damage == "Дробящий" else damage
            case "Слайм":
                damage = (damage - attaker.weapon.damage) if attaker.weapon.type_damage == "Рубящий" else damage
            case "Голем":
                damage = damage - goal.stamina
    text = f"Атакует {attaker.name}, нанося {damage} урона"
    goal.helth -= damage
    goal.helth = 0 if goal.helth <= 0 else goal.helth
    return text, goal, attaker
