class PrioridadeStrategy:

    def definir_prioridade(self):
        pass


class PrioridadeBaixa(PrioridadeStrategy):

    def definir_prioridade(self):
        return "baixa"


class PrioridadeMedia(PrioridadeStrategy):

    def definir_prioridade(self):
        return "media"


class PrioridadeAlta(PrioridadeStrategy):

    def definir_prioridade(self):
        return "alta"