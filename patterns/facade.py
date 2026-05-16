from core.models import Ticket
from .observer import SistemaNotificacao, EmailNotifier


class AtendimentoFacade:

    def abrir_chamado(
        self,
        titulo,
        descricao,
        prioridade,
        usuario
    ):

        ticket = Ticket.objects.create(
            titulo=titulo,
            descricao=descricao,
            prioridade=prioridade,
            usuario=usuario
        )

        sistema = SistemaNotificacao()

        sistema.adicionar(EmailNotifier())

        sistema.notificar(
            f"Novo chamado aberto: {titulo}"
        )

        return ticket