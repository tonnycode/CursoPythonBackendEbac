from pydantic import BaseModel


menu_opcao = [
    'Cadastrar produto',
    'Listar produtos',
    'Atualizar produto',
    'Registrar entrada no estoque',
    'Registrar saída do estoque',
    'Consultar produto pelo ID',
    'Consultar histórico',
    'Exibir relatório',
    'Sair']

def menu_principal():
    menu = [f'{num} - {valor}' for num,valor in enumerate(menu_opcao,1)]

    for mostrar in menu:
        print(mostrar)
    print()

class Produtos(BaseModel):
    id: int
    nome: str
    preco: float
    quantidade: int

lista = []

#cadastrar produto
def cadastrar_produto():
    id = len(lista) + 1
    nome = input('nome do produto: ')
    preco = float(input('preco: '))
    quantidade = int(input('quantidade: '))
    
    novo_produto = Produtos(       #nao precisa herdar necessarimente a classe dos produtos,chamando igua uma funcao
        id = id,
        nome = nome,
        preco = preco,
        quantidade = quantidade
    )
    lista.append(novo_produto)
    print('produto cadastrado com sucesso!!!')

#com BaseModel para acessar se usar variavel.obejeto e nao colchetes
def listar_produtos():
    if not lista:
        print('nao ha produto na lista')
    else:
        for i in lista:
            print(f'id: {i.id}')
            print(f'nome: {i.nome}')
            print(f'preco: {i.preco}')
            print(f'quantidade: {i.quantidade}')
            print()
    print()

def atualizar_produtos():
    encontrado = False
    if not lista:
        print('nao foi encontrado nenhum produto na lista')
    else: 
        opcao = input('nome do produto: ')
        
        for i in lista:
            if opcao == i.nome:
                encontrado = True

                try:
                    preco = float(input('preco: '))
                    quantidade = int(input('quantidade'))

                    if preco <=  0 or quantidade < 0:
                        print('valores invalidos')
                    else:
                        i.preco = preco
                        i.quantidade = quantidade

                except ValueError:
                    print('digite apenas numeros')
                break 
    if not encontrado:
        print('produto nao encontrado')

def entrada_estoque():
    encontrado = False

    if not lista:
        print('nao foi encontrado nenhum produto na lista')
    else:
        opcao = input('nome do produto: ')

        for i in lista:
            if opcao == i.nome:
                encontrado = True

                try:
                    quantidade = int(input('digite a nova quantidade: '))
                    if quantidade <= 0:
                        print('valores invalidos')
                    else:
                        i.quantidade += quantidade
                        print('entrada registrada com sucesso!!!')

                except ValueError:
                    print('digite apenas numeros')
                break
    if not encontrado:
        print('produto nao encontrado')

def saida_estoque():
    encontrado = False

    if not lista:
        print('nao foi encontrado nenhum produto na lista')
    else:
        opcao = input('nome do produto')

        for i in lista:
            if opcao == i.nome:
                encontrado = True

                try:
                    quantidade = int(input('digite a que saiu: '))
                    if quantidade <= 0:
                        print('quantidade invalida')
                    elif quantidade > i.quantidade:
                        print('estoque insuficiente')
                    else:
                        i.quantidade -= quantidade
                except ValueError:
                    print('digite apenas numeros')
                break
    if not encontrado:
        print('produto nao encontrado')
                    
while True:
    menu_principal()
    while True:
        try:
            opcao = int(input('opcao: '))
            if opcao in [1,2,3,4,5,6,7,8,9]:
                break
            else:
                print('opcao invalida')
                continue
        except ValueError:
            print('so aceitamos numeros')
            continue

    if opcao == 9:
        print('obrigado por usar meu programa')
        break

    if opcao == 1:
        cadastrar_produto()

    if opcao == 2:
        listar_produtos()

    if opcao == 3:
        atualizar_produtos()

    if opcao == 4:
        entrada_estoque()

    if opcao == 5: 
        saida_estoque()