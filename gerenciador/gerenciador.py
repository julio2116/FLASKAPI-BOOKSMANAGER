from ..livro.livro import Livro

class Gerenciador():
    def __init__(self, livro: Livro, usuario):
        self.livro = livro
        self.usuario = usuario

    @property
    def livro(self):
        return self.__livro
    
    @property
    def usuario(self):
        return self.__usuario
    
    @livro.setter
    def livro(self, valor= None):
        if(valor is None or not isinstance(valor, Livro)):
            raise ValueError("Livro precisa ser do tipo Livro")
        self.__livro = valor

    @usuario.setter
    def usuario(self, valor):
        if(valor in None or isinstance(valor, str)):
            raise ValueError("Usuario precisa ser do tipo string")
        self.__usuario = valor


    def iniciar_leitura(self):
