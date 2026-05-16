from django.shortcuts import render, redirect

from django.contrib.auth import authenticate
from django.contrib.auth import login
from django.contrib.auth import logout

from django.contrib.auth.decorators import login_required

from patterns.facade import AtendimentoFacade

from .models import Ticket, User


def index(request):

    return render(
        request,
        'core/index.html'
    )


def login_view(request):

    if request.method == 'POST':

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('/dashboard/')

    return render(
        request,
        'core/login.html'
    )


@login_required
def dashboard(request):

    total_chamados = Ticket.objects.count()

    total_professores = User.objects.filter(
        tipo='professor'
    ).count()

    total_duvidas = Ticket.objects.filter(
        status='aberto'
    ).count()

    chamados_abertos = Ticket.objects.filter(
        status='aberto'
    ).count()

    chamados_andamento = Ticket.objects.filter(
        status='andamento'
    ).count()

    chamados_fechados = Ticket.objects.filter(
        status='fechado'
    ).count()

    context = {

        'total_chamados': total_chamados,
        'total_professores': total_professores,
        'total_duvidas': total_duvidas,

        'abertos': chamados_abertos,
        'andamento': chamados_andamento,
        'fechados': chamados_fechados,

    }

    return render(
        request,
        'core/dashboard.html',
        context
    )


def logout_view(request):

    logout(request)

    return redirect('/')


@login_required
def chamados(request):

    if request.method == 'POST':

        titulo = request.POST['titulo']
        descricao = request.POST['descricao']
        prioridade = request.POST['prioridade']

        facade = AtendimentoFacade()

        facade.abrir_chamado(
            titulo,
            descricao,
            prioridade,
            request.user
        )

        return redirect('/dashboard/')

    return render(
        request,
        'core/chamados.html'
    )


@login_required
def lista_chamados(request):

    tickets = Ticket.objects.all().order_by(
        '-criado_em'
    )

    context = {

        'tickets': tickets

    }

    return render(
        request,
        'core/lista_chamados.html',
        context
    )


@login_required
def professor_dashboard(request):

    if request.user.tipo != 'professor':

        return redirect('/dashboard/')

    tickets = Ticket.objects.all().order_by(
        '-criado_em'
    )

    context = {

        'tickets': tickets

    }

    return render(
        request,
        'core/professor_dashboard.html',
        context
    )


@login_required
def responder_chamado(request, ticket_id):

    if request.user.tipo != 'professor':

        return redirect('/dashboard/')

    ticket = Ticket.objects.get(
        id=ticket_id
    )

    if request.method == 'POST':

        resposta = request.POST['resposta']
        status = request.POST['status']

        ticket.resposta = resposta
        ticket.status = status

        ticket.save()

        return redirect('/professor/')

    context = {

        'ticket': ticket

    }

    return render(
        request,
        'core/responder_chamado.html',
        context
    )