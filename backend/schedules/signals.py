# pedagogy/schedules/signals.py

from django.db.models.signals import post_save
from django.dispatch import receiver
from audit.models import AuditLog

@receiver(post_save, sender=Schedule)
def log_schedule(sender, instance, created, **kwargs):
    AuditLog.objects.create(
        usuario=None,  # preenchido na view/service
        modulo='Horário',
        acao='Criado' if created else 'Atualizado',
        detalhes={
            'turma': str(instance.turma),
            'disciplina': str(instance.disciplina),
            'professor': str(instance.professor),
            'dia': instance.dia_semana,
            'inicio': str(instance.hora_inicio),
            'fim': str(instance.hora_fim),
        }
    )
