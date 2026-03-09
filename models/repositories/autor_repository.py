from models.autor import Autor


class AutorRepository:

    def __init__(self):
        self.autores = {}

    def add(self, autor: Autor):
        self.autores[autor.id] = autor

    def remove(self, autor_id: str):
        if autor_id in self.autores:
            del self.autores[autor_id]

    def get(self, autor_id: str):
        return self.autores.get(autor_id)

    def list(self):
        return list(self.autores.values())

    def find_by_nome(self, nome: str):

        return [
            a for a in self.autores.values()
            if nome.lower() in a.nome.lower()
        ]

    def find_by_nacionalidade(self, nacionalidade: str):

        return [
            a for a in self.autores.values()
            if nacionalidade.lower() == a.nacionalidade.lower()
        ]