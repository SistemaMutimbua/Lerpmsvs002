from django.urls import path
from . import views

urlpatterns = [
    path("lancar/<int:disciplina_id>/", views.lancar_nota, name="lancar_nota"),
    path("lista/<int:disciplina_id>/", views.lista_notas, name="lista_notas"),
    path("fechar/professor/<int:disciplina_id>/", views.fechar_notas_professor, name="fechar_professor"),
    path("fechar/diretor/<int:disciplina_id>/", views.fechar_notas_diretor, name="fechar_diretor"),
]
