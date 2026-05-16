from django.urls import path

from . import views


urlpatterns = [

    path(
        '',
        views.index,
        name='index'
    ),

    path(
        'login/',
        views.login_view,
        name='login'
    ),

    path(
        'dashboard/',
        views.dashboard,
        name='dashboard'
    ),

    path(
        'logout/',
        views.logout_view,
        name='logout'
    ),

    path(
        'chamados/',
        views.chamados,
        name='chamados'
    ),

    path(
        'lista-chamados/',
        views.lista_chamados,
        name='lista_chamados'
    ),

    path(
        'professor/',
        views.professor_dashboard,
        name='professor_dashboard'
    ),

    path(
        'responder/<int:ticket_id>/',
        views.responder_chamado,
        name='responder_chamado'
    ),

]