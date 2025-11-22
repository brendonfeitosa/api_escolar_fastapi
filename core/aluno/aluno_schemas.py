from pydantic import BaseModel
from typing import Optional

class AlunoInput(BaseModel):
    nome: str
    idade: int
    cpf: str

class AlunoUpdate(BaseModel):
    id: int
    nome: str
    idade: int
    cpf: str
