def base(): 
    print('---VERIFICADOR DE RECUPERACAO---')
    print('esse programa ira verificar se vc ficou ou nao de recuperacao')
    print('portugues')
    print('matematica')
    print('historia')
    print('escolha uma opcao pra verificar se vc ficou de recuperacao ou nao')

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
for i in range(1, bimestre + 1):
    nota = int(input(f'bimestre {i}: '))

    notas[opcao][f'bimestre {i}'] = nota

print(notas)