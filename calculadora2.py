
menu_opcoes = ['soma', 'subtracao', 'divisao', 'multiplicacao'] 

def parte_menu():
    print('---CALCULADORA---')

    menu = [f'{formas} - {num}'for formas, num in enumerate(menu_opcoes, 1)]

    for mostrar_menu in menu:
        print(mostrar_menu)

continuar = 'sim'

while continuar in ['sim', 's']: 

    parte_menu()

    print()
    print('digite a operacao q deseja: ')

    
    while True:
        escolha = input('operacao: ').strip().lower()

        if escolha in ['1','2','3','4']:
            operacao = menu_opcoes[int(escolha) - 1]
            break 
        elif escolha in menu_opcoes:
            operacao = escolha
            break
        else: 
            print('erro, tente novamente')

    while True: 
        try: 
            numero = float(input('digite um numero: '))
            numero2 = float(input('digite outro numero: '))
            break
        except ValueError: 
            print('digite apenas numeros!!!')
#operacoes matematicas

#soma
    soma = lambda a, b: a + b

#subtracao
    subtracao = lambda a, b: a - b

#divisao
    divisao = lambda a, b: a / b

#multiplicacao 
    mult = lambda a, b: a * b 

    try: 
        if operacao == 'soma':
            somas = soma(numero, numero2)
            print(f'a soma dos itens é {somas}')
        elif operacao == 'subtracao':
            sub = subtracao(numero, numero2)
            print(f'a subtracao dos itens é {sub}')
        elif operacao == 'divisao':
            while True:
                if numero2 == 0:
                    print('erro, nao é possivel realizar divisao por 0')
                    while True:
                        try:
                            numero2 = float(input('digite outro numero: '))
                            break
                        except ValueError:
                            print('erro, tente novamente')
                    
                else:
                    div = divisao(numero, numero2)
                    print(f'a divisao dos itens é {div}')
                    break
        elif operacao == 'multiplicacao': 
            multiplicacao = mult(numero, numero2)
            print(f'a multiplicacao dos itens é {multiplicacao}')

    except ZeroDivisionError: 
        print('erro')

    print('digite sim/nao se gostaria ou n de continuar: ')

    while True:
        continuar = input('resposta: ').lower().strip()
        if continuar in ['sim', 's',]:
            break

        elif continuar in ['nao', 'n']:
            print('obrigado por usar meu programa')
            exit()  

        else: 
            print('reposta invalida, digite sim ou nao!!!')