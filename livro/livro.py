from enums.tipo import Tipo
from enums.status import Status

class Livro:
    def __init__(self, titulo: str, autor: str, ano: int, tipo: Tipo, genero: str, paginas: int, status: Status):
        self.titulo = titulo
        self.autor = autor
        self.ano = ano
        self.tipo = tipo
        self.genero = genero
        self.paginas = paginas
        self.status = status

    @property
    def titulo(self):
        return self.__titulo
    
    @property
    def autor(self):
        return self.__autor
    
    @property
    def ano(self):
        return self.__ano
    
    @property
    def genero(self):
        return self.__genero
    
    @property
    def paginas(self):
        return self.__paginas
    
    @property
    def status(self):
        return self.__status

    @titulo.setter
    def titulo(self, valor):
        self.validar_strings("Titulo", valor)
        self.__titulo = valor

    @autor.setter
    def autor(self, valor):
        self.validar_strings("Autor", valor)
        self.__autor = valor

    @ano.setter
    def ano(self, valor):
        self.validar_strings("Ano", valor)
        self.__ano = valor

    @tipo.setter
    def tipo(self, valor= None):
        if(valor is None or not isinstance(valor, Tipo)):
            raise ValueError("Tipo deve ser um enum")

    @genero.setter
    def genero(self, valor):
        self.validar_strings("Genero", valor)
        self.__genero = valor

    @paginas.setter
    def paginas(self, valor):
        self.validar_strings("Paginas", valor)
        self.__paginas = valor

    @status.setter
    def status(self, valor= None):
        if(valor is None or not isinstance(valor, Status)):
            raise ValueError("Status deve ser um enum")


    # helpers

    def validar_strings(campo, valor= None):
        if(valor is None or not isinstance(valor, str) or len(valor) < 1 or valor.isspace()):
            raise ValueError(f"{campo} deve ser uma string válida")