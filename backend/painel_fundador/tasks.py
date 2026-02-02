from datetime import date, timedelta
from escolas.models import Escola
from .services import criar_alerta
from django.contrib.auth.models import User

def checar_licencas():
    hoje = date.today()
    usuarios = User.objects.filter(is_superuser=True)
    for escola in Escola.objects.all():
        dias_para_expirar = (escola.data_expiracao_licenca - hoje).days

        if dias_para_expirar < 0:
            # Licença expirada
            criar_alerta(
                escola=escola,
                titulo="Licença Expirada",
                mensagem=f"A licença da escola {escola.nome} expirou. Ação necessária: bloquear ou renovar.",
                tipo='licenca',
                usuarios=usuarios
            )
        elif dias_para_expirar <= 5:
            # Aviso antecipado
            criar_alerta(
                escola=escola,
                titulo="Licença prestes a expirar",
                mensagem=f"A licença da escola {escola.nome} expira em {dias_para_expirar} dias.",
                tipo='licenca',
                usuarios=usuarios
            )
