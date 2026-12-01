print('---CALCULADORA---')

opcoes = ['soma', 'subtracao', 'divisao', 'multiplicacao'] 

menu = [f'{formas} - {num}'for formas, num in enumerate(opcoes, 1)]

for mostrar_menu in menu:
    print(mostrar_menu)

print()
print('digite a operacao q deseja: ')

while True:
    operacao = str(input('operacao: ')).lower().strip()

    if operacao not in opcoes:
        print('erro, tente novamente')
    else: 
        break

#operacoes matematicas

#soma
soma = lambda a , b: a + b

resultado = soma(10, 5)

print(resultado)