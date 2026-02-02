from .models import AuditLog

def registrar_acao(usuario, acao, descricao):
    AuditLog.objects.create(
        usuario=usuario,
        acao=acao,
        descricao=descricao
    )
