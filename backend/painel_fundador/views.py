from django.shortcuts import render
from .models import Alerta, Escola

def painel_fundador(request):
    escolas = Escola.objects.all().order_by('nome')
    alertas = Alerta.objects.filter(resolvido=False).order_by('-criado_em')[:50]

    escolas_online = [e for e in escolas if e.online]
    escolas_offline = [e for e in escolas if not e.online]

    alertas_licenca = [a for a in alertas if a.tipo == 'licenca']
    alertas_auditoria = [a for a in alertas if a.tipo == 'auditoria']

    return render(request, "fundador/painel.html", {
        "escolas_online": escolas_online,
        "escolas_offline": escolas_offline,
        "alertas_licenca": alertas_licenca,
        "alertas_auditoria": alertas_auditoria,
        "alertas": alertas
    })
