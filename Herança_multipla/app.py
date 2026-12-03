
# Classe Pai
class Animal:
    def __init__(self, nome):
        self.nome = nome


# Classes intermediárias
class Predador(Animal):
    def cacando(self):
        print(f'{self.nome} está caçando!')


class Presa(Animal):
    def fugindo(self):
        print(f'{self.nome} está fugindo!')


# Classes Filhas
class Coelho(Presa):
    pass


class Tigre(Predador):
    pass


class Golfinho(Predador, Presa):
    pass


# Criando objetos
coelho1 = Coelho('Teo')
tigre1 = Tigre('Leo')
golfinho1 = Golfinho('Billy')

# Chamando métodos
coelho1.fugindo()
tigre1.cacando()
golfinho1.cacando()
golfinho1.fugindo()
