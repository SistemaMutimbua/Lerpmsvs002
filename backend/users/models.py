from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    ROLE_CHOICES = [
        ('ADMIN', 'Administrador'),
        ('SECRETARY', 'Secretário'),
        ('TEACHER', 'Professor'),
        ('STUDENT', 'Aluno'),
        ('DIRECTOR', 'Diretor Pedagógico'),
    ]

    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    approved = models.BooleanField(default=False)  # precisa aprovação do admin

    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"
