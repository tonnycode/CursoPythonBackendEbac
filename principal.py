class Animal:
    def __init__(self, nome, idade, som):
        self.nome = nome
        self.idade = idade
        self.som = som

    def emitir_som(self):
        print(self.som) 

    def mostrar_informacoes(self):
        print(f"nome: {self.nome}")
        print(f"idade: {self.idade}")
        print(f"o animal emitiu {self.som} ")

class cachorro(Animal):
    pass

class gato(Animal):
    pass

cachorro1 = cachorro("rex", 4, "au au")
cachorro1.mostrar_informacoes()
print('-----------------')
gato1 = gato("felix,", 7, "miau miau")
gato1.mostrar_informacoes()