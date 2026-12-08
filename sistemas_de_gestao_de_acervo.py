#O que deve ser entregue
#Um programa Python com um menu funcional: adicionar livro, listar livros, remover livro, atualizar quantidade, registrar empréstimo, exibir histórico de empréstimos e sair
#Os livros armazenados em um dicionário, seguindo a estrutura pedida (título como chave; autor e quantidade como valores)
#O histórico de empréstimos armazenado em uma lista, com título e quantidade emprestada em cada entrada
menu_opcoes = ['adicionar livro', 'listar livros', 'remover livro', 'atualizar quantidade', 'registrar emprestimo', 'exibir historico de emprestimos', 'sair']

def menu_principal(): 
    print('---menu---')
    menu = [f'{formas} - {num}'for formas, num in enumerate(menu_opcoes,1)]

    for mostrar in menu:
        print(mostrar)

biblioteca = {
    'Dom Casmurro': {
        'autor': 'Machado de Assis',
        'quantidade': 5
    },
    'O Pequeno Príncipe': {
        'autor': 'Antoine de Saint-Exupéry',
        'quantidade': 8
    },
    '1984': {
        'autor': 'George Orwell',
        'quantidade': 4
    },
    'A Revolução dos Bichos': {
        'autor': 'George Orwell',
        'quantidade': 6
    },
    'Harry Potter e a Pedra Filosofal': {
        'autor': 'J.K. Rowling',
        'quantidade': 10
    },
    'O Hobbit': {
        'autor': 'J.R.R. Tolkien',
        'quantidade': 3
    },
    'A Culpa é das Estrelas': {
        'autor': 'John Green',
        'quantidade': 7
    },
    'O Código Da Vinci': {
        'autor': 'Dan Brown',
        'quantidade': 4
    },
    'Percy Jackson e o Ladrão de Raios': {
        'autor': 'Rick Riordan',
        'quantidade': 9
    },
    'Capitães da Areia': {
        'autor': 'Jorge Amado',
        'quantidade': 5
    },
    'O Alquimista': {
        'autor': 'Paulo Coelho',
        'quantidade': 6
    },
    'A Metamorfose': {
        'autor': 'Franz Kafka',
        'quantidade': 3
    },
    'Orgulho e Preconceito': {
        'autor': 'Jane Austen',
        'quantidade': 4
    },
    'It: A Coisa': {
        'autor': 'Stephen King',
        'quantidade': 2
    },
    'O Diário de Anne Frank': {
        'autor': 'Anne Frank',
        'quantidade': 5
    }
}



class organizador_biblioteca(): 
    def __init__(self):
        pass

    def biblioteca_organizada(self):
        biblioteca_ordenada = sorted(biblioteca)

        for titulo in biblioteca_ordenada:
            autor = biblioteca[titulo]['autor']
            quantidade = biblioteca[titulo]['quantidade']

            print()
            print(f'{titulo} - autor - {autor} quantidade - {quantidade}')

def verificador_titulo():
    opcao = input('digite sua opcao: ').strip()
    while True:
        if opcao not in biblioteca:
            print('opcao n existe nessa biblioteca, tente novamente')
            opcao = input('digite sua opcao: ').strip()
        else:
            return opcao

def adicionar_titulo():
    titulo = input('titulo: ').strip()
    
    print('digite o autor')
    autor = input('autor: ').strip()
    
    print('digite a quantidade de livros')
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
        print('esse livro ja tem na nossa biblioteca a quantidade esta se aderindo a nossa')
        biblioteca[titulo]['quantidade'] += quantidade
    
    else:
        biblioteca[titulo] = {
            'autor': autor,
            'quantidade': quantidade
            }
        print('livro cadastrado com sucesso')
    

def remover_titulo(titulo): 
    del biblioteca[titulo]
    print('o item removido com sucesso !!!')

def atualizar_quantidade():
    titulo = input('digite o titulo: ').strip()

    if titulo not in biblioteca:
        print('livro nao encontrado')
        return
    
  
    while True:
        try:
            quantidade = int(input('quantidade: '))

            if quantidade <= 0:
                print('opcao invalida, n aceitamos numeros negativos')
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
    while True: 
        try:
            quantidade = int(input('quantidade: '))

            if quantidade <= 0:
                print('digite um numero maior que 0/zero ')
                continue

            if biblioteca[titulo]['quantidade'] == 0:
                print('impossivel fazer o emprestimo desse titulo')
                return
    
    
            elif quantidade > biblioteca[titulo]['quantidade']:
                print('impossivel realizar o emprestimo') 
    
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
        print(f'voce pegou esses titulos: {historico}')

continuar = 'sim'
while continuar in ['sim', 's']:
    menu_principal()

    print('escolha uma opcao: ')
    
    class opcoesGerais(): 
        def __init__(self, escolha):
            self.escolha = escolha

        def executar(self):
            opcoes = {
                '1': 'adicionar livros', 
                '2': 'listar livros', 
                '3': 'remover livros',
                '4': 'atualizar lista',
                '5': 'registrar emprestimo',
                '6': 'exibir historico', 
                '7': 'sair'
            }

            if self.escolha == '7':
                print('obrigado por usar o programa')
                return

            print(opcoes.get(self.escolha, 'opcao invalida'))

    opcao = input('digite sua opcao: ')
    while True:
        if opcao in ['1','2','3','4','5','6','7']:
            break
        else:
            print('opcao invalida, tente novamente')
            opcao = input('digite sua opcao: ')

    opcao_selecionada = opcoesGerais(opcao)
    opcao_selecionada.executar()
    if opcao == '7':
        break

    print()

#secao de operar na biblioteca


#adicionar titulos - 1
    if opcao  == '1':
        print('adicione um titulo')

        adicionar_titulo()


#listar titulos - 2
    elif opcao == '2': 
        biblioteca_organizada = organizador_biblioteca()
        biblioteca_organizada.biblioteca_organizada()


#remover titulo - 3
    elif opcao == '3':
        biblioteca_organizada = organizador_biblioteca()
        biblioteca_organizada.biblioteca_organizada()

        print()
        print('deseja titulo deseja remover? ')

        titulo = verificador_titulo()

        remover_titulo(titulo)

        print(biblioteca)

#atualizar quantidade - 4
    elif opcao == '4':
        biblioteca_organizada = organizador_biblioteca()
        biblioteca_organizada.biblioteca_organizada()

        print()
        print('escolha o titulo e atualize sua quantidade')
        print()

# atualizar quantidade
        atualizar_quantidade()

#registrar o emprestimo
    elif opcao == '5': 

        biblioteca_organizada = organizador_biblioteca()
        biblioteca_organizada.biblioteca_organizada()

        print('escolha qual titulo deseja realizar o emprestimo ')

        titulo = verificador_titulo()

        emprestimo_de_titulos(titulo)

#historico de emprestimos
    elif opcao == '6': 
        print('historico de emprestimos')
        historico_de_emprestimo()
#loop
    print('digite se gostaria de continuar')
    continuar = input('escolha sim/nao: ')

    while True:
        if continuar in ['sim','s', 'n', 'nao']:
            if continuar in ['sim', 's']: 
                print('perfeito')
                break
            else: 
                print('obrigado por usar o programa')
                break
        else:
            print('reposta invalida, tente novamente')
            continuar = input('escolha sim/nao:')