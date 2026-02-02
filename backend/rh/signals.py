from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import FolhaPagamento
from notificacoes.services import notificar

@receiver(post_save, sender=FolhaPagamento)
def notificar_folha_criada(sender, instance, created, **kwargs):
    if created:
        notificar(
            titulo="Folha de Pagamento",
            mensagem="Nova folha de pagamento gerada.",
            perfil_destino="ADMIN"
        )
