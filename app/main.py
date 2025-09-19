from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse, RedirectResponse

from app.jinja2_settings import templates
from app.utils import fight_rounds, make_plaer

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
                return "выиграл"  # страница с вывод победы над противником
        else:
            next_attak = players[0].enemy
            next_go = players[0]
            if next_attak.helth <= 0:
                return "выиграл"  # страница с вывод победы над противником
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
async def opt_attaker(attaker=Form(...), goal=Form(...)):
    global next_attak
    global next_go
    next_attak = attaker
    next_go = goal
    return RedirectResponse("/fight", status_code=302)
