
# Sistema de Escola

class Escola:
    def __init__(self, nome, idade, status):
        self.nome = nome
        self.idade = idade
        self.status = status

    def apresentar(self):
        print(f'Meu nome é {self.nome}')


    def verificar_status(self): 
        print(f'Status:{self.nome}')

class Aluno(Escola):
    def __init__(self, nome, idade, status, ano):
        super().__init__(nome, idade, status)
        self.ano = ano

    def apresentar(self):
        super().apresentar()
        print(f'Tenho {self.idade} anos e estou no {self.ano}º ano')


class Professor(Escola):
    def __init__(self, nome, idade, status, materia, bloco):
        super().__init__(nome, idade, status)
        self.materia = materia
        self.bloco = bloco

    def apresentar(self):
        super().apresentar()
        print(f'Ensino {self.materia} no {self.bloco}')


class Assistente(Escola):
    def __init__(self, nome, idade, status, bloco):
        super().__init__(nome, idade, status)
        self.bloco = bloco

    def apresentar(self):
        super().apresentar()
        print(f'Trabalho no {self.bloco}')


a1 = Aluno('Marcos', 12, True, 8)
p1 = Professor('Roberto', 34, True, 'Geometria', 'Bloco B')
as1 = Assistente('Ana Maria', 29, False, 'Bloco C')

a1.apresentar()
p1.apresentar()
as1.apresentar()
