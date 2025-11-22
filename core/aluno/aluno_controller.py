from fastapi import APIRouter, HTTPException
from fastapi import Body

from .aluno import Aluno
from .aluno_service import AlunoService
from .aluno_schemas import AlunoInput, AlunoUpdate
from core.validator.validator import validar_dados_aluno

aluno_service = AlunoService()
aluno_controller = APIRouter(prefix="/alunos", tags=["Alunos"])

# ============================================================
# GET /alunos
# ============================================================

@aluno_controller.get(
    "/",
    summary="Listar todos os alunos",
    description="Retorna todos os alunos cadastrados."
)
async def list_all():
    return aluno_service.list_all()


# ============================================================
# POST /alunos
# ============================================================

@aluno_controller.post(
    "/",
    summary="Cadastrar novo aluno",
    description="Cria um novo aluno no sistema.",
    status_code=201
)
async def includ_new(
    dados: AlunoInput = Body(
        example={
            "nome": "João Silva",
            "idade": 25,
            "cpf": "12345678900"
        }
    )
):
    validacao = validar_dados_aluno(cpf=dados.cpf, nome=dados.nome, idade=dados.idade)
    if validacao is not True:
        raise HTTPException(status_code=400, detail=validacao)
    novo_aluno = Aluno(id=0, nome=dados.nome, idade=dados.idade, cpf=dados.cpf)
    aluno = aluno_service.includ_new(novo_aluno)
    return aluno


# ============================================================
# GET /alunos/{id}
# ============================================================

@aluno_controller.get(
    "/{id}",
    summary="Buscar aluno por ID",
    description="Retorna os dados de um aluno pelo seu ID."
)
async def list_by_id(id: int):
    aluno = aluno_service.list_by_id(id)
    if aluno:
        return aluno
    else:
        raise HTTPException(status_code=404, detail="Aluno não encontrado")


# ============================================================
# DELETE /alunos/{id}
# ============================================================

@aluno_controller.delete(
    "/{id}",
    summary="Excluir aluno",
    description="Remove um aluno pelo ID."
)
async def delete(id: int):
    sucesso = aluno_service.delete(id)
    return {"sucesso": sucesso}


# ============================================================
# PUT /alunos
# ============================================================

@aluno_controller.put(
    "/",
    summary="Atualizar aluno",
    description="Atualiza os dados de um aluno existente."
)
async def update(
    dados: AlunoUpdate = Body(
        example={
            "id": 3,
            "nome": "Brendon Atualizado",
            "idade": 26,
            "cpf": "98765432100"
        }
    )
):
    validacao = validar_dados_aluno(cpf=dados.cpf, nome=dados.nome, idade=dados.idade)
    if validacao is not True:
        raise HTTPException(status_code=400, detail=validacao)
    obj_aluno = Aluno(id=dados.id, nome=dados.nome, idade=dados.idade, cpf=dados.cpf)
    aluno = aluno_service.update(obj_aluno)
    if aluno:
        return aluno

    raise HTTPException(status_code=404, detail="Aluno não encontrado")
