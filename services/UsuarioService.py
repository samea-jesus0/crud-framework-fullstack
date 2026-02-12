from models.Usuario import Usuario


class UsuarioService:
    def __init__(self):
        self._usuarios = []

    def create_usuario(self, id_usuario, nome, email, senha, cpf):
        if self.get_usuario_by_cpf(cpf):
            return None

        usuario = Usuario(id_usuario, nome, email, senha, cpf)
        self._usuarios.append(usuario)
        return usuario

    def get_all_usuarios(self):
        return [usuario.to_dict() for usuario in self._usuarios]

    def get_usuario_by_cpf(self, cpf):
        for usuario in self._usuarios:
            if usuario.cpf == cpf:
                return usuario
        return None

    def delete_usuario_by_cpf(self, cpf):
        usuario = self.get_usuario_by_cpf(cpf)
        if not usuario:
            return False

        self._usuarios.remove(usuario)
        return True


usuario_service = UsuarioService()
