from services.biblioteca_service import BibliotecaService


class BibliotecaController:

    def __init__(self):
        self.service = BibliotecaService()

    def criar_autor(self, nome, nacionalidade, genero):

        return self.service.adicionar_autor(
            nome,
            nacionalidade,
            genero
        )

    def buscar_autor_nome(self, nome):

        return self.service.buscar_autor_nome(nome)

    def criar_livro(self, titulo, autor_id, paginas, genero, descricao):

        return self.service.adicionar_livro(
            titulo,
            autor_id,
            paginas,
            genero,
            descricao
        )

    def buscar_livro_genero(self, genero):

        return self.service.buscar_livro_genero(genero)