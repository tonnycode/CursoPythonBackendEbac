opcoes_menu = ['consultar saldo','realizar deposito','realizar saque','historico de movimentacao','sair do programa']

def menu_principal(): 
    print('---MENU---')
    menu = [f'{formas} - {num}'for formas,num in enumerate(opcoes_menu,1)]

    for mostrar in menu:
        print(mostrar)

meu_saldo = 1000
historico_geral = []

def consultar_saldo():
    print(f'seu saldo bancario atual é {meu_saldo}')
    print()

def realizar_deposito():
    global meu_saldo
    print(f'seu saldo é {meu_saldo}')
    try: 
        deposito = float(input('quanto deseja depositar: '))
        if deposito <= 0:
            print('impossivel realizar deposito, 0 ou numeros negativos n sao aceitos')
        else:
            meu_saldo += deposito
            historico_geral.append({
                'tipo': 'deposito',
                'valor': deposito
            })
            print('deposito realizado com sucesso')

    except ValueError:
        print('digite apenas numeros')
    print()

def realizar_saque():
    global meu_saldo
    print(f'seu saldo atual é {meu_saldo}')
    try:
        saque = float(input('valor do saque: '))
        if saque <= 0:
            print('erro')
        elif saque > meu_saldo:
            print('saldo insuficiente')
        else:
            meu_saldo -= saque
            historico_geral.append({
                'tipo': 'saque',
                'valor': saque
            })
            print('saque realizado!!!')

    except ValueError:
        print ('digite apenas numeros')

def historico_movimentacao():
    print('---historico de emprestimos---')
    if not historico_geral:
        print('nao existe movimentacao')
    else: 
        for historico in historico_geral:
            print(f"tipo: {historico['tipo']}")
            print(f"valor: {historico['valor']}")
    print()

while True:
    menu_principal()
    print()
    while True:
        try: 
            opcao = int(input('escolha a opcao: '))
            if opcao in [1, 2, 3, 4, 5]: 
                break
            else:
                print('opcao invalida')
                print()
                continue
        except ValueError:
            print('nao tem essa opcao ')
            continue

    if opcao == 5: 
        print('obrigado por usar meu programa')
        break

    if opcao == 1:
        consultar_saldo()

    if opcao == 2:
        realizar_deposito()

    if opcao == 3:
        realizar_saque()

    if opcao == 4:
        historico_movimentacao()