from django.urls import path
from . import views

urlpatterns = [
    path("nova/", views.nova_turma, name="nova_turma"),
    path("", views.lista_turmas, name="lista_turmas"),
    path("detalhes/<int:turma_id>/", views.detalhes_turma, name="detalhes_turma"),
]
