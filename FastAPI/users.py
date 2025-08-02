from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    id: int
    name: str
    surname: str
    age: int
    url: str

users_list = [User(name="Kevin",surname="Ramírez",age=25,url="https://www.linkedin.com/in/kevin-ramirez-sistemas/", id = 1),
                User(name="Santiago",surname="Montoya",age=23,url="https://www.linkedin.com/in/kevin-ramirez-sistemas/", id = 2),
                User(name="Esteban",surname="Algarra",age=21,url="https://www.linkedin.com/in/kevin-ramirez-sistemas/", id = 3)]

@app.get("/usersjson")
async def UsersJson():
    return [{"name" : "Kevin","surname" : "Ramírez","url" : "https://www.linkedin.com/in/kevin-ramirez-sistemas/"},
        {"name" : "Santiago","surname" : "Montoya","url" : "https://www.linkedin.com/in/kevin-ramirez-sistemas/"},
        {"name" : "Esteban","surname" : "Montoya","url" : "https://www.linkedin.com/in/esteban/"}]

@app.get("/users")
async def UsersList():
    return users_list

#Path
@app.get("/user/{id}")
async def user(id:int):
    return search_user(id)

#Query
@app.get("/user/")
async def userquery(id:int):
    return search_user(id)
    
def search_user(id:int):
    users = filter(lambda user: user.id == id, users_list)
    try:
        return list(users)[0]
    except:
        return "No existe"
    
@app.post("/user/")
async def user(user: User):
    if type(search_user(user.id)) == User:
        return {"Error" : "Usuario ya existe"}
    else:
        users_list.append(user)
        return user

@app.put("/user/")
async def user(user: User):

    found = False

    for index, usuario in enumerate(users_list):
        if usuario.id == user.id:
            users_list[index] = user
            found = True

    if not found:
        return {"Error" : "No se encontro el usuario"}
    else:
        return user
    
@app.delete("/user/{id}")
async def user(id: int):

    found = False

    for index, usuario in enumerate(users_list):
        if usuario.id == id:
            del users_list[index]
            found = True
            return {"Listo": "Se elimino el usuario correctamente"}
    if not found:
        return {"Error" : "No se encontro el usuario"}
