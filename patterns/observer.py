class Observer:

    def update(self, mensagem):
        pass


class EmailNotifier(Observer):

    def update(self, mensagem):
        print(f"📧 Email enviado: {mensagem}")


class SistemaNotificacao:

    def __init__(self):
        self.observers = []

    def adicionar(self, observer):
        self.observers.append(observer)

    def notificar(self, mensagem):

        for observer in self.observers:
            observer.update(mensagem)