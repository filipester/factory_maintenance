from fastapi import FastAPI, HTTPException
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

@app.get("/equipamentos/{id}")
def buscar_id(id: int):
    if id in equipamentos_dict:
        return equipamentos_dict[id]
    else:
        raise HTTPException(status_code=404, detail="Id do equipamento não encontrado")

@app.put("/equipamentos/{id}")
def editar_equipamento(id: int, equipamento: Equipamento):
    if id not in equipamentos_dict:
        raise HTTPException(status_code=404, detail="Id do equipamento não encontrado")

    equip_com_id = EquipamentoComId(**equipamento.model_dump(), id=id)
    equipamentos_dict[id] = equip_com_id
    return equip_com_id

@app.delete("/equipamentos/{id}", status_code= 204)
def apagar_equipamento(id: int):
    if id not in equipamentos_dict:
        raise HTTPException(status_code=404, detail="Id do equipamento não encontrado")
    del equipamentos_dict[id]