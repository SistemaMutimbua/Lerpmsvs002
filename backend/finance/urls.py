from django.urls import path
from . import views

app_name = "finance"

urlpatterns = [
    path("", views.lista_financeira, name="lista_financeira"),
    path("pagar/<uuid:invoice_id>/", views.pagar_invoice, name="pagar_invoice"),
]
