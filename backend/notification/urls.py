from django.urls import path
from notifications import views

app_name = 'notifications'

urlpatterns = [
    path('', views.lista_notificacoes, name='lista_notificacoes'),
    path('nova/', views.nova_notificacao, name='nova_notificacao'),
]
