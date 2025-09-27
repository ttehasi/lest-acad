import random

from fastapi import FastAPI, Form, Request
from fastapi.responses import FileResponse, HTMLResponse, RedirectResponse

from app.jinja2_settings import templates
from app.models.enemy import Dragon, Ghost, Goblin, Golem, Skeleton, Slime
from app.models.plaer import Plaer
from app.utils import fight_rounds, make_plaer

MAPPING = {
    0: Goblin,
    1: Skeleton,
    2: Slime,
    3: Ghost,
    4: Golem,
    5: Dragon,
}

app = FastAPI()

players = []

next_attak = None
next_go = None


@app.post("/")
async def select(request: Request, select: str = Form(...)):
    plaer = make_plaer(select)
    players.append(plaer)
    return RedirectResponse("/fight", status_code=302)


@app.get("/fight")
async def fight(request: Request):
    try:
        plaer = players[0]
    except Exception:
        return {"mess": "Необходимо создать персонажа"}
    global next_attak
    global next_go
    if next_attak:
        if next_attak == "Персонаж":
            next_attak = players[0]
            next_go = players[0].enemy
            if next_attak.helth <= 0:
                # return 'проебал' # страница проигрыша
                text = "Ты проиграл, начни заново"
                return templates.TemplateResponse(
                    "proe.html",
                    {
                        "request": request,
                        "plaer": plaer,
                        "text": text,
                    },
                )
            elif next_go.helth <= 0:
                # return "выиграл"  # страница с вывод победы над противником
                if plaer.level < 3:
                    plaer.level += 1
                # plaer.helth = plaer.max_hp + plaer.stamina
                # plaer.max_hp = plaer.max_hp + plaer.stamina
                plaer.count_win += 1
                plaer.hod = 0
                if plaer.count_win >= 5:
                    text = "Победа, ты успешно одолел всех врагов!"
                else:
                    text = "Ты победил, у тебя есть возможность сменить класс."
                return templates.TemplateResponse(
                    "win.html",
                    {
                        "request": request,
                        "plaer": plaer,
                        "text": text,
                    },
                )
        else:
            next_attak = players[0].enemy
            next_go = players[0]
            if next_attak.helth <= 0:
                # return "выиграл"  # страница с вывод победы над противником
                if plaer.level < 3:
                    plaer.level += 1
                # plaer.helth = plaer.max_hp + plaer.stamina
                # plaer.max_hp = plaer.max_hp + plaer.stamina
                plaer.count_win += 1
                plaer.hod = 0
                if plaer.count_win >= 5:
                    text = "Победа, ты успешно одолел всех врагов!"
                else:
                    text = "Ты победил, у тебя есть возможность сменить класс."
                return templates.TemplateResponse(
                    "win.html",
                    {
                        "request": request,
                        "plaer": plaer,
                        "text": text,
                    },
                )
            elif next_go.helth <= 0:
                # return 'проебал' # страница проигрыша
                return templates.TemplateResponse(
                    "proe.html",
                    {
                        "request": request,
                        "plaer": plaer,
                        "text": text,
                    },
                )

        # return next_attak, next_go
    text, next_attaker, next_goal = fight_rounds(plaer=plaer, enemy=plaer.enemy, attaker=next_attak, goal=next_go)
    return templates.TemplateResponse(
        "fight.html",
        {"request": request, "plaer": plaer, "text": text, "next_attaker": next_attaker, "next_goal": next_goal},
    )


@app.get("/", response_class=HTMLResponse)
async def temp_req(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/restart")
async def restart(request: Request):
    players.clear()
    return RedirectResponse("/", status_code=302)


@app.post("/fight")
async def opt_attaker(request: Request, attaker=Form(...), goal=Form(...)):
    global next_attak
    global next_go
    next_attak = attaker
    next_go = goal
    return RedirectResponse("/fight", status_code=302)


@app.post("/weap")
def weap(request: Request, Yes: str = Form(...)):
    plaer = players[0]

    if Yes == "Беру":
        plaer.weapon = plaer.enemy.after_win
    plaer.enemy = MAPPING.get(random.randint(0, 5))()
    # plaer.level += 1
    global next_attak
    global next_go
    next_attak = None
    next_go = None
    return RedirectResponse("/fight", 302)


@app.post("/changecls")
def change_class(request: Request, select: str = Form(...)):
    plaer = players[0]
    count_win = plaer.count_win
    new_plaer = Plaer(
        pers_class=select,
        power=plaer.power,
        agility=plaer.agility,
        stamina=plaer.stamina,
        enemy=plaer.enemy,
        level=plaer.level,
    )
    new_plaer.helth = new_plaer.max_hp + new_plaer.stamina
    new_plaer.max_hp = new_plaer.max_hp + new_plaer.stamina
    new_plaer.count_win = count_win
    new_plaer.pers_class = select
    players[0] = new_plaer
    text1 = "С противника выпало оружие."  # {plaer.enemy.after_win.name}'
    text2 = "берешь вместо своего?"
    return templates.TemplateResponse(
        "smena_weapon.html",
        {"request": request, "plaer": new_plaer, "text1": text1, "text2": text2},
    )


@app.get("/docum")
def doc(request: Request):
    return FileResponse("/../Тестовое_задание_Программирование_M8eiC2f.pdf")
