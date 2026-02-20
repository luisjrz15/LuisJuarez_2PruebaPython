from sqlalchemy import Column,Integer,String,Text
from db import Base

class Incidencia(Base):
    __tablename__="incidencias"

    id=Column(Integer,primary_key=True)
    titulo=Column(String(150))
    descripcion=Column(Text)
    prioridad=Column(String(20))
    estado=Column(String(20))