menu_opcoes = ['adicionar livro', 'listar livros', 'remover livro', 'atualizar quantidade', 'registrar emprestimo', 'exibir historico de emprestimos', 'sair']

def menu_principal(): 
    print('---MENU---')
    menu = [f'{formas} - {num}'for formas, num in enumerate(menu_opcoes,1)]

    for mostrar in menu:
        print(mostrar)

biblioteca = {}

class OrganizadorBiblioteca(): 
    def biblioteca_organizada(self):
        biblioteca_ordenada = sorted(biblioteca)

        for titulo in biblioteca_ordenada:
            autor = biblioteca[titulo]['autor']
            quantidade = biblioteca[titulo]['quantidade']

            print(f'{titulo} - {autor} - {quantidade} disponiveis')

def verificador_titulo():
    opcao = input('digite o titulo: ').strip()

    if opcao not in biblioteca:
        print('livro nao encontrado')
        return None
    else:
        return opcao

def adicionar_titulo():
    titulo = input('titulo: ').strip()
    
    autor = input('autor: ').strip()
    
    while True: 
        try:
            quantidade = int(input('quantidade: '))

            if quantidade <= 0:
                print('digite uma quantidade maior que zero ')
            else:
                break

        except ValueError:
            print('digite apenas numeros ')
    
    if titulo in biblioteca: 
        print('livro ja cadastrado quantidade esta se aderindo a nossa')
        biblioteca[titulo]['quantidade'] += quantidade
    
    else:
        biblioteca[titulo] = {
            'autor': autor,
            'quantidade': quantidade
            }
        print('livro cadastrado com sucesso')
        print()
    
def remover_titulo(titulo): 
    del biblioteca[titulo]
    print('o item removido com sucesso !!!')

def atualizar_quantidade():

    if not biblioteca:
        print('nao existem livros cadastrados na biblioteca')
        return
    
    titulo = input('digite o titulo: ').strip()

    if titulo not in biblioteca:
        print('livro nao encontrado')
        return
    
  
    while True:
        try:
            quantidade = int(input('quantidade: '))

            if quantidade <= 0:
                print('opcao invalida, nao aceitamos numeros negativos')
                continue

            else:
                biblioteca[titulo]['quantidade'] = quantidade
                print()
                print('quantidade atualizada !!!')
                break
        except ValueError:
            print('digite apenas numeros')

#historico de emprestimo
historico = []


def emprestimo_de_titulos(titulo):
    if biblioteca[titulo]['quantidade'] == 0:
        print('impossivel realizar emprestimo')
        return

    while True: 
        try:
            quantidade = int(input('quantidade: '))

            if quantidade <= 0:
                print('digite um numero maior que 0 ')
                continue

            elif quantidade > biblioteca[titulo]['quantidade']:
                print('impossivel realizar o emprestimo') 
                continue

            else: 
                biblioteca[titulo]['quantidade'] -= quantidade 
                    
                print('emprestimo realizado')
    
                historico.append({
                    'titulo': titulo,
                    'quantidade': quantidade
                })
                break

        except ValueError: 
            print('digite apenas numeros')

def historico_de_emprestimo():
    if len(historico) == 0:
        print('nenhum emprestimo realizado')
    else:
        print(f'voce realizou {len(historico)} emprestimos')

        for emprestimo in historico:
            titulo = emprestimo['titulo']
            quantidade = emprestimo['quantidade']

            print(f'{titulo} - {quantidade} exemplares')
            
while True:
    menu_principal()

    opcao = input('digite sua opcao: ')
    while True:
        if opcao in ['1','2','3','4','5','6','7']:
            break
        else:
            print('opcao invalida, tente novamente')
            opcao = input('digite sua opcao: ')

    if opcao == '7':
        print('obrigado por usar meu programa')
        break

    print()

#adicionar titulos - 1
    if opcao  == '1':
        print('adicione um titulo')

        adicionar_titulo()

#listar titulos - 2
    elif opcao == '2': 
        if not biblioteca:
            print('nao existem livros cadastrados no momento')
        else: 
            biblioteca_organizada = OrganizadorBiblioteca()
            biblioteca_organizada.biblioteca_organizada()
        print()

#remover titulo - 3
    elif opcao == '3':
        if not biblioteca:
            print('nao existem livros cadastrados na biblioteca')
        else:
            biblioteca_organizada = OrganizadorBiblioteca()
            biblioteca_organizada.biblioteca_organizada()

            print()
            print('deseja titulo deseja remover? ')

            titulo = verificador_titulo()
            if titulo is not None:
                remover_titulo(titulo)

#atualizar quantidade - 4
    elif opcao == '4':
        if not biblioteca: 
            print('nao existem livros cadastrados na biblioteca')
        else: 
            biblioteca_organizada = OrganizadorBiblioteca()
            biblioteca_organizada.biblioteca_organizada()

# atualizar quantidade
            print('escolha o titulo e atualize sua quantidade')
            atualizar_quantidade()
            print()

#registrar o emprestimo
    elif opcao == '5': 
        if not biblioteca:
            print('nao existem livros cadastrados na biblioteca')
        else:
            biblioteca_organizada = OrganizadorBiblioteca()
            biblioteca_organizada.biblioteca_organizada()

            print('escolha qual titulo deseja realizar o emprestimo ')

            titulo = verificador_titulo()

            if titulo is not None:
                emprestimo_de_titulos(titulo)

#historico de emprestimos
    elif opcao == '6': 
        print('historico de emprestimos')
        historico_de_emprestimo()