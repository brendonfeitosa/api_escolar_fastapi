from .aluno import Aluno
from .aluno_repository import AlunoRepository


class AlunoService:
    def __init__(self):
        self.repository = AlunoRepository()

    def list_all(self):
        return self.repository.list_all()
    
    def includ_new(self, aluno):
        if isinstance(aluno, Aluno):
            return self.repository.includ_new(aluno)
        else:
            return None
    
    def update(self, aluno):
        if isinstance(aluno, Aluno):
            if aluno.id > 0:
                return self.repository.update(aluno)
            else:
                return "ID do aluno é obrigatório para a atualização!"
        else:
            return None
        
    def delete(self, aluno_id):
        sucesso = self.repository.delete(aluno_id)
        if not sucesso:
            return None
        else:
            return {"id": aluno_id, "removido": True}
    
    def list_by_id(self, aluno_id):
        aluno = self.repository.list_by_id(aluno_id)
        if not aluno:
            return None
        else:
            return aluno