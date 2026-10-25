
class Animal:
    def __init__(self, nome, cor, especie):
        self.nome = nome
        self.cor = cor
        self.especie = especie

    def apresentar(self):
        print(f'Eu sou o {self.especie} chamado {self.nome}')


class Gato(Animal):
    pass

class Cachorro(Animal): 
    pass 

class Elefante(Animal): 
    pass

gato1 = Gato('Felix', 'Branco', 'Siamese')
gato1.apresentar() 

cachorro1 = Cachorro('Russo','Preto','Pastor Alemão') 
cachorro1.apresentar()

elefante1 = Elefante('Fred','Marrom',' elefante Asiatico') 
elefante1.apresentar()
