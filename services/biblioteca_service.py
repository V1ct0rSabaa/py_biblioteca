import uuid

from models.autor import Autor
from models.livro import Livro
from models.estado_livro import EstadoLivro

from models.repositories.autor_repository import AutorRepository
from models.repositories.livro_repository import LivroRepository


class BibliotecaService:

    _instance = None

    def __new__(cls):

        if cls._instance is None:
            cls._instance = super().__new__(cls)

            cls._instance.autor_repo = AutorRepository()
            cls._instance.livro_repo = LivroRepository()

        return cls._instance

    # ------------------
    # AUTORES
    # ------------------

    def adicionar_autor(self, nome, nacionalidade, genero):

        autor = Autor(
            id=str(uuid.uuid4()),
            nome=nome,
            nacionalidade=nacionalidade,
            genero=genero
        )

        self.autor_repo.add(autor)

        return autor

    def remover_autor(self, autor_id):

        livros = self.livro_repo.find_by_autor(autor_id)

        if livros:
            raise ValueError("Autor possui livros cadastrados")

        self.autor_repo.remove(autor_id)

    def buscar_autor_nome(self, nome):

        return self.autor_repo.find_by_nome(nome)

    def buscar_autor_id(self, autor_id):

        autor = self.autor_repo.get(autor_id)

        if autor:
            return [autor]

        return []

    def buscar_autor_nacionalidade(self, nacionalidade):

        return self.autor_repo.find_by_nacionalidade(nacionalidade)

    # ------------------
    # LIVROS
    # ------------------

    def adicionar_livro(self, titulo, autor_id, paginas, genero, descricao=None):

        autor = self.autor_repo.get(autor_id)

        if not autor:
            raise ValueError("Autor inexistente")

        for livro in self.livro_repo.list():
            if livro.titulo == titulo and livro.autor_id == autor_id:
                raise ValueError("Livro já cadastrado para esse autor")

        livro = Livro(
            id=str(uuid.uuid4()),
            titulo=titulo,
            autor_id=autor_id,
            paginas=paginas,
            genero=genero,
            descricao=descricao,
            estado=EstadoLivro.LIVRE
        )

        self.livro_repo.add(livro)

        return livro

    def buscar_livro_id(self, livro_id):

        livro = self.livro_repo.get(livro_id)

        if livro:
            return [livro]

        return []

    def buscar_livro_genero(self, genero):

        return self.livro_repo.find_by_genero(genero)

    def buscar_livro_autor(self, autor_id):

        return self.livro_repo.find_by_autor(autor_id)