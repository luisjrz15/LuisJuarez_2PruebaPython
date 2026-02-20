from fastapi import FastAPI,Depends
from sqlalchemy.orm import Session
from db import get_db
from models import Incidencia
from auth import router as auth_router
from deps import get_current_user
from pydantic import BaseModel

app=FastAPI()
app.include_router(auth_router)

class IncidenciaCreate(BaseModel):
    titulo:str
    descripcion:str
    prioridad:str
    estado:str

@app.get("/incidencias")
def listar(db:Session=Depends(get_db)):
    return db.query(Incidencia).all()

@app.post("/incidencias")
def crear(inc:IncidenciaCreate,db:Session=Depends(get_db),user:str=Depends(get_current_user)):
    nueva=Incidencia(**inc.dict())
    db.add(nueva)
    db.commit()
    return nueva

@app.get("/privado")
def privado(user:str=Depends(get_current_user)):
    return {"usuario":user}