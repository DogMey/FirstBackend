"""
Inicia el server: uvicorn main:app --reload (Ctrl C - Detener)
Documentacion Swagger: /docs
Documentacion Redocly: /redoc
"""

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return "Hola FastAPI"

@app.get("/user")
async def user():
    return {
        "username" : "DogMey",
        "name" : "Kevin",
        "subname" : "Ramírez"
    }

@app.get("/link")
async def link():
    return {
        "Linkedin" : "https://www.linkedin.com/in/kevin-ramirez-sistemas/"
    }