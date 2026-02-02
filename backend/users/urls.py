from django.urls import path
from . import views

app_name = "users"

urlpatterns = [
    path("cadastro/", views.cadastro_usuario, name="cadastro_usuario"),
    path("aprovar/<int:user_id>/", views.aprovar_usuario, name="aprovar_usuario"),
]
