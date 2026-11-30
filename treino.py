# Crie uma classe chamada Produto com os seguintes atributos:
# - nome
# - preco
# - quantidade

class Produto:
    def __init__(self, nome, preco, quantidade):
        self.nome = nome
        self.preco = preco
        self.quantidade = quantidade

    def mostrar_informacoes(self):
        print(f"produto = {self.nome}")
        print(f"preco = {self.preco}")
        print(f"quantidade = {self.quantidade}")

    def valor_total(self): 
        total = self.preco * self.quantidade
        print(f'o valor total dos produtos juntos é {total}')
        

produtos1 = Produto('teclado',150, 3)

produtos1.mostrar_informacoes()
print('----------')
produtos1.valor_total()


# Crie um método chamado mostrar_informacoes() que mostre:
# Produto: Teclado
# Preço: R$ 150
# Quantidade: 3


# Crie um método chamado valor_total() que retorne:
# O preço multiplicado pela quantidade.

# Exemplo de resultado esperado:
# Valor total: R$ 450


    # Escreva seu código aqui


# Crie um objeto da classe Produto com os seguintes dados:
# Nome: Teclado
# Preço: 150
# Quantidade: 3


# Chame os dois métodos para testar seu código.