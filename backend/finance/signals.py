from django.db.models.signals import post_save
from django.dispatch import receiver
from students.models import Student
from finance.services.invoice_generator import gerar_financeiro_inicial

@receiver(post_save, sender=Student)
def criar_financeiro_aluno(sender, instance, created, **kwargs):
    if created:
        gerar_financeiro_inicial(instance)
