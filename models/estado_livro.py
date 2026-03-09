from enum import Enum


class EstadoLivro(Enum):
    LIVRE = "livre"
    EMPRESTADO = "emprestado"
    INDISPONIVEL = "indisponivel"