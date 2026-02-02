from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.utils import timezone
import uuid

class User(AbstractBaseUser, PermissionsMixin):
    PERFIS = (
        ('ADMIN', 'Administrador'),
        ('SECRETARIO', 'Secretário'),
        ('PROFESSOR', 'Professor'),
        ('DIRETOR', 'Diretor Pedagógico'),
        ('ALUNO', 'Aluno'),
        ('RH', 'RH'),
    )

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    nome = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    perfil = models.CharField(max_length=20, choices=PERFIS)

    is_active = models.BooleanField(default=False)   # só após aprovação
    is_staff = models.BooleanField(default=False)

    codigo_acesso = models.CharField(max_length=6, null=True, blank=True)
    codigo_expira_em = models.DateTimeField(null=True, blank=True)

    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['nome']

    def __str__(self):
        return f"{self.nome} ({self.perfil})"
