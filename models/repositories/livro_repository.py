from models.livro import Livro


class LivroRepository:

    def __init__(self):
        self.livros = {}

    def add(self, livro: Livro):
        self.livros[livro.id] = livro

    def remove(self, livro_id: str):
        if livro_id in self.livros:
            del self.livros[livro_id]

    def get(self, livro_id: str):
        return self.livros.get(livro_id)

    def list(self):
        return list(self.livros.values())

    def find_by_genero(self, genero):

        return [
            l for l in self.livros.values()
            if genero.lower() == l.genero.lower()
        ]

    def find_by_autor(self, autor_id):

        return [
            l for l in self.livros.values()
            if l.autor_id == autor_id
        ]