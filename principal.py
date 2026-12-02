def base(): 
    print('---VERIFICADOR DE RECUPERACAO---')
    print('esse programa ira verificar se vc ficou ou nao de recuperacao')
    print('portugues')
    print('matematica')
    print('historia')
    print('escolha uma opcao pra verificar se vc ficou de recuperacao ou nao')

continuar = 'sim'
while continuar in ['sim', 's']: 

    base()

    materias = ['portugues','matematica','historia']

    opcao = input('digite a materia: ').strip().lower()

    while True:
        if opcao not in materias:
            print('tente novamente')
            opcao = input('digite a materia: ').strip().lower()
        else:
            print(f'voce escolheu {opcao}')
            break

    print()
    print('digite quantos bimestres ja passaram: ')
    bimestre = int(input('quantidade de bimestres: '))

    while True:
        if bimestre < 1 or bimestre > 4: 
            print('erro, tente novamente')
            bimestre = int(input('quantidade de bimestre: '))
        else:
            break

    notas = {}

    notas[opcao] = {}

    print('escreva sua nota em cada bimestre')

    def receber_notas():
        media = 0 
        for i in range(1, bimestre + 1):
            while True:
                nota = float(input(f'bimestre {i}: '))

                if nota < 0 or nota > 10: 
                    print('erro')
                else: 
                    notas[opcao][f'bimestre {i}'] = nota
                    media += nota
                    break

        media = media/bimestre
        print()
        print(f'sua media foi: {media}')
        if media >= 7: 
            print('voce foi aprovado')
        else: 
            print('voce esta de recuperacao')

    receber_notas()


    print()
    print('deseja continuar?')
    while True: 
        continuar = input('digite sua opcao sim/nao ').lower().strip()

        if continuar in ['sim', 's', 'nao', 'n']:
            break
        else: 
            print('erro')