from django.urls import path
from . import views

urlpatterns = [
    path("cadastro/", views.cadastro_usuario, name="cadastro_usuario"),
    path("aprovar/", views.aprovar_usuarios, name="aprovar_usuarios"),
    path("validar-codigo/", views.validar_codigo, name="validar_codigo"),
]
