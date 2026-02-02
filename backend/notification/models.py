from django.db import models
from django.contrib.auth import get_user_model
from django.utils import timezone

User = get_user_model()

class Notification(models.Model):
    STATUS_CHOICES = [
        ('PENDENTE', 'Pendente'),
        ('ENVIADA', 'Enviada'),
        ('LIDA', 'Lida')
    ]

    PUBLICO_CHOICES = [
        ('TODOS', 'Todos'),
        ('SECRETARIO', 'Secretário'),
        ('PROFESSOR', 'Professor'),
        ('ALUNO', 'Aluno'),
        ('DIRETOR', 'Diretor Pedagógico'),
    ]

    titulo = models.CharField(max_length=200)
    mensagem = models.TextField()
    criado_por = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    publico = models.CharField(max_length=20, choices=PUBLICO_CHOICES, default='TODOS')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDENTE')
    criado_em = models.DateTimeField(auto_now_add=True)
    enviado_em = models.DateTimeField(null=True, blank=True)

    def marcar_enviada(self):
        self.status = 'ENVIADA'
        self.enviado_em = timezone.now()
        self.save()

    def __str__(self):
        return f"{self.titulo} ({self.publico})"
