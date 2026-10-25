class Pessoa:
  def __init__(self,nome,idade): 
    self.nome = nome 
    self.idade = idade 

  def apresentar(self): 
    print(f'Olá o meu nome é {self.nome} e tenho {self.idade} de idade')   

class Funcionario(Pessoa): 
   pass 

class Cliente(Pessoa): 
  pass 

f1 = Funcionario("Maria",38) 
f1.apresentar() 

c1 = Cliente('arthur',16) 
c1.apresentar()





