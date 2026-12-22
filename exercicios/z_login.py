from fastapi import FastAPI, HTTPException, Body

app = FastAPI()

usuarios = []

# o Body() é usado pra receber informacoes no corpo requisitado, pode receber em JSON
@app.post('/cadastro')
def cadastro(nome: str = Body(), email: str = Body(), senha: str = Body()):
#id automatico
    id = len(usuarios) + 1
    cadastro_usuarios = {
        'id': id,
        'nome': nome,
        'email': email,
        'senha': senha
    }
    if not nome.strip() or not email.strip() or not senha.strip():
#mensagem de erro usando o sistema http
        raise HTTPException(
            status_code=400,
            detail='campo vazio'
        )
#necessario sempre percorre a lista ja q ele recebe a biblioteca
    for usuario in usuarios:
        if usuario['email'] == email:

            raise HTTPException(
                status_code=409,
                detail='Usuario ja cadastrado'
            )
        
    usuarios.append(cadastro_usuarios)
    return {'message':'usuario cadastrado'}

@app.post('/login')
def login(email: str = Body(), senha: str = Body()):
    for i in usuarios:
        if i['email'] == email:
            if i['senha'] == senha:
                return {'message':'usuario encontrado'}

            else:
                raise HTTPException(
                    status_code=401,
                    detail='senha incorreta'
                )

    raise HTTPException(
        status_code=404,
        detail='usuario nao encontrado'
    )

@app.get('/usuarios')
def listar_usuarios():
    listar = [] 
    for usuario in usuarios:
        listar.append({
            'id': usuario['id'],
            'nome': usuario['nome'],
            'email': usuario['email'] 
        })

    return listar 

@app.get('/usuarios/{id}')
def listar_id(id: int):
    for usuario in usuarios:
        if usuario['id'] == id:
            return usuario['nome']
        
    raise HTTPException(
        status_code=404,
        detail='Usuario nao encontrado'
    )