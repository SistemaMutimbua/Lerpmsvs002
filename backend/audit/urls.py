from django.urls import path
from . import views

app_name = "audit"

urlpatterns = [
    path("", views.listar_auditoria, name="listar_auditoria"),
]
