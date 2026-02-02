from django.db.models.signals import post_save
from django.dispatch import receiver
from finance.models import Invoice
from notifications.models import Notification

@receiver(post_save, sender=Invoice)
def gerar_notificacao_invoice(sender, instance, created, **kwargs):
    """
    Quando uma invoice é gerada ou atualizada, cria notificação automática
    """
    if created:
        Notification.objects.create(
            titulo=f"Nova {instance.tipo} para {instance.aluno.nome}",
            mensagem=f"Uma nova {instance.tipo.lower()} foi gerada no valor de {instance.valor} para {instance.aluno.nome}.",
            publico='ALUNO',
            status='PENDENTE'
        )
    elif instance.status == 'PAGO':
        Notification.objects.create(
            titulo=f"{instance.tipo} paga",
            mensagem=f"A {instance.tipo.lower()} de {instance.aluno.nome} no valor de {instance.valor} foi paga.",
            publico='ALUNO',
            status='PENDENTE'
        )
    elif instance.status == 'EXTORNADO':
        Notification.objects.create(
            titulo=f"{instance.tipo} extornada",
            mensagem=f"A {instance.tipo.lower()} de {instance.aluno.nome} foi extornada. Justificativa: {instance.justificativa_extorno}",
            publico='ALUNO',
            status='PENDENTE'
        )
