# importar o fastapi
from fastapi import FastAPI, Body

app = FastAPI()

tarefas = []

#@app.post cria uma rota q no caso é terefas, usando junto com um metodo logo em seguida 'def'
@app.post('/tarefas')
def adcionar_terefa(dados: dict = Body (...)):
    nova_tarefa = {
        'nome': dados['nome'],
        'descricao':dados['descricao'],
        'concluida': False
    }

    tarefas.append(nova_tarefa)
    return {'message':'tarefa adcionada'}

@app.get('/tarefas')
def listar_terefas():
    return tarefas

@app.put('/tarefas')
def concluir_tarefas(nome: str):
    for tarefa in tarefas:
        if tarefa['nome'] == nome:
            tarefa['concluida'] = True
            return tarefa
        
    return {'message':'tarefa concluida'}

@app.delete('/tarefas')
def deletar_terefa(nome: str):
    for tarefa in tarefas:
        if tarefa['nome'] == nome:
            tarefas.remove(tarefa)
            return {'message':'terefa removida'}

    return {'message':'tarefa n encontrada'}
    
