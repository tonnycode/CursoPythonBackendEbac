from fastapi import FastAPI

app = FastAPI()

alunos = [] 

@app.post('/alunos')
def cadastrar_alunos(id: int, nome: str, idade: int):
    cadastro = {
        'id': id, 
        'nome': nome,
        'idade': idade
    }
    alunos.append(cadastro)
    return alunos

@app.get('/alunos')
def listar_alunos(): 
    return alunos

@app.put('/alunos/{aluno_id}')
def atualizar_informacoes(aluno_id: int,nome: str,idade: int):
    for aluno in alunos:
        if aluno['id'] == aluno_id:
            aluno['nome'] = nome
            aluno['idade'] = idade
            return {'message':'informacoes atualizadas'}

    return {'message':'aluno nao encontrado'}

@app.delete('/alunos/{aluno_id}')
def deletar_informacoes(aluno_id: int):
    for aluno in alunos:
        if aluno['id'] == aluno_id:
            alunos.remove(aluno)
            return {'message':'aluno deletado do historico'}
        
    return {'message':'aluno n encontrado'}