from django.db import models
from escolas.models import Escola
from django.contrib.auth.models import User

class Alerta(models.Model):
    TIPO_CHOICES = [
        ('licenca', 'Licença'),
        ('auditoria', 'Auditoria'),
        ('sistema', 'Sistema')
    ]

    escola = models.ForeignKey(Escola, on_delete=models.CASCADE, null=True, blank=True)
    titulo = models.CharField(max_length=200)
    mensagem = models.TextField()
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    criado_em = models.DateTimeField(auto_now_add=True)
    resolvido = models.BooleanField(default=False)
    usuarios_notificados = models.ManyToManyField(User, blank=True)

    def __str__(self):
        return f"{self.tipo} - {self.titulo} ({self.escola})"
