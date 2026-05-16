from core.models import User


class UserFactory:

    @staticmethod
    def criar_usuario(nome, email, tipo):

        return User.objects.create(
            nome=nome,
            email=email,
            tipo=tipo
        )