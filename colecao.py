from livro.livro import Livro

class Colecao:
    def __init__(self, lista: list | str, livro: Livro):
        self.lista = lista

    def criar_nova_leitura(self, livro: Livro):
        self.leitura.append({livro.titulo: livro})