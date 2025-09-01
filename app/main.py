from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from app.jinja2_settings import templates

app = FastAPI()


class Calc(BaseModel):
    num1: int
    num2: int


@app.get("/")
async def index():
    return {"message": "Hellow world"}


@app.get("/in", response_class=HTMLResponse)
async def temp_req(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/calculate")
async def calc(request: Request, num1: int = Form(), num2: int = Form()):
    return {"result": num1 + num2}
