from django.db import models

from django.contrib.auth.models import AbstractUser


class User(AbstractUser):

    TIPOS = (

        ('aluno', 'Aluno'),
        ('professor', 'Professor'),
        ('admin', 'Administrador'),

    )

    tipo = models.CharField(
        max_length=20,
        choices=TIPOS,
        default='aluno'
    )

    def __str__(self):

        return self.username


class Ticket(models.Model):

    PRIORIDADES = (

        ('baixa', 'Baixa'),
        ('media', 'Média'),
        ('alta', 'Alta'),

    )

    STATUS = (

        ('aberto', 'Aberto'),
        ('andamento', 'Em andamento'),
        ('fechado', 'Fechado'),

    )

    titulo = models.CharField(
        max_length=200
    )

    descricao = models.TextField()

    prioridade = models.CharField(
        max_length=20,
        choices=PRIORIDADES
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS,
        default='aberto'
    )

    resposta = models.TextField(
        blank=True,
        null=True
    )

    usuario = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    criado_em = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return self.titulo