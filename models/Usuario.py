from dataclasses import dataclass


@dataclass
class Usuario:
    id_usuario: str
    nome: str
    email: str
    senha: str
    cpf: str

    def to_dict(self):
        return {
            "id_usuario": self.id_usuario,
            "nome": self.nome,
            "email": self.email,
            "cpf": self.cpf,
        }
