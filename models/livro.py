from dataclasses import dataclass
from models.estado_livro import EstadoLivro


@dataclass
class Livro:

    id: str
    titulo: str
    autor_id: str
    paginas: int
    genero: str
    descricao: str | None
    estado: EstadoLivro