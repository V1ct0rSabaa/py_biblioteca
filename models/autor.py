from dataclasses import dataclass


@dataclass
class Autor:
    id: str
    nome: str
    nacionalidade: str
    genero: str