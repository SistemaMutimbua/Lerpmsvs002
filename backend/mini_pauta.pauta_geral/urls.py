from django.urls import path
from . import views

urlpatterns = [
    path('mini-pautas/', views.lista_mini_pautas, name='lista_mini_pautas'),
    path('mini-pauta/fechar/<int:mini_pauta_id>/', views.fechar_mini_pauta, name='fechar_mini_pauta'),
    path('mini-pauta/pdf/<int:aluno_id>/<str:ano_lectivo>/', views.gerar_pdf_mini_pauta, name='gerar_pdf_mini_pauta'),

    path('pautas/', views.lista_pautas, name='lista_pautas'),
    path('pauta/fechar/diretor/<int:pauta_id>/', views.fechar_pauta_geral_diretor, name='fechar_pauta_diretor'),
    path('pauta/fechar/admin/<int:pauta_id>/', views.fechar_pauta_admin, name='fechar_pauta_admin'),
    path('pauta/pdf/<int:turma_id>/<str:ano_lectivo>/', views.gerar_pdf_pauta_geral, name='gerar_pdf_pauta_geral'),
]
