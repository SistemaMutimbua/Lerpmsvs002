from django.db import models
import uuid

class School(models.Model):
    PLANOS = (
        ('STANDARD', 'Standard'),
        ('GOLDEN', 'Golden'),
    )

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    nome = models.CharField(max_length=200)
    nuit = models.CharField(max_length=50)
    localizacao = models.CharField(max_length=200)
    contactos = models.CharField(max_length=150)
    email = models.EmailField()

    plano = models.CharField(max_length=20, choices=PLANOS)
    licenca_expira_em = models.DateTimeField()

    ativa = models.BooleanField(default=True)

    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nome
