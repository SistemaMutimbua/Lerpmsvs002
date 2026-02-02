from django.shortcuts import render
from .models import AuditLog

def listar_auditoria(request):
    logs = AuditLog.objects.all().order_by('-timestamp')
    return render(request, "audit/lista_auditoria.html", {"logs": logs})
