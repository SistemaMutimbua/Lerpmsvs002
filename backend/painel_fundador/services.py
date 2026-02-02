from datetime import date, timedelta
from django.core.mail import send_mail
from .models import Alerta
from escolas.models import Escola
from django.contrib.auth.models import User

# Função para gerar alerta
def criar_alerta(escola, titulo, mensagem, tipo='sistema', usuarios=None, enviar_email=True):
    alerta = Alerta.objects.create(
        escola=escola,
        titulo=titulo,
        mensagem=mensagem,
        tipo=tipo
    )
    if usuarios:
        alerta.usuarios_notificados.set(usuarios)
    else:
        # Notifica admins se não especificado
        admins = User.objects.filter(is_superuser=True)
        alerta.usuarios_notificados.set(admins)

    alerta.save()

    # Envio de e-mail
    if enviar_email:
        for user in alerta.usuarios_notificados.all():
            send_mail(
                subject=f"[LERP] {titulo}",
                message=mensagem,
                from_email="noreply@lerp.com",
                recipient_list=[user.email],
                fail_silently=True
            )
    return alerta
