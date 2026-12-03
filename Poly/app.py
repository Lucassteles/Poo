#Polymorphism 
class Personagens(): 
    def falar(self): 
        print('Eu sou um personagem')


class Guerreiro(Personagens): 
    def falar(self): 
        print('Eu sou  um guerreiro fore e desetemido')

class Mago(Personagens): 
    def falar(self): 
        print('Eu sou  um mago sábio e poderoso!')

class Arqueiro(Personagens): 
    def falar(self): 
        print('Eu sou um arqueiro rápido e destemido')



#Criar os Objetos: 

personagens = [Guerreiro(),Mago(),Arqueiro()] 

for p in personagens: 
 p.falar()