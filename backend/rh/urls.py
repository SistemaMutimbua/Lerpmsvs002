from django.urls import path
from . import views

app_name = 'rh'

urlpatterns = [
    path('funcionarios/', views.lista_funcionarios, name='lista_funcionarios'),
    path('funcionarios/novo/', views.novo_funcionario, name='novo_funcionario'),
    path('folha/', views.folha_pagamento, name='folha_pagamento'),
    path('ferias/', views.ferias, name='ferias'),
    path('relatorios/', views.relatorios_rh, name='relatorios_rh'),
]
