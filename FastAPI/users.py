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

@app.get("/userslist")
async def UsersList():
    return users_list

#Path
@app.get("/user/{id}")
async def user(id:int):
    search_user(id)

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