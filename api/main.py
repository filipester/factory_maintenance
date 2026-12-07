from fastapi import FastAPI
from pydantic import BaseModel
from typing import Literal

app = FastAPI()

class Equipamento(BaseModel):
    codigo: str
    nome: str
    setor: str
    criticidade: Literal["A", "B", "C"]
    ativo: bool = True

class EquipamentoComId(Equipamento):
    id: int

equipamentos_dict = {}

proximo_id = 1

@app.post("/equipamentos", status_code=201)
def criar_equipamento(equipamento: Equipamento):
    global proximo_id
    equip_com_id = EquipamentoComId(**equipamento.model_dump(), id=proximo_id)
    equipamentos_dict[proximo_id] = equip_com_id
    proximo_id = proximo_id +1
    return equip_com_id


@app.get("/")
def raiz():
    return {"mensagem": "ok"}

@app.get("/equipamentos")
def listar_equipamentos():
    return list(equipamentos_dict.values())