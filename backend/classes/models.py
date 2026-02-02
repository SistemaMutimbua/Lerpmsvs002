from django.db import models
from apps.students.models import Student
from apps.users.models import User

class Class(models.Model):
    codigo = models.CharField(max_length=10, unique=True)
    nome = models.CharField(max_length=50)
    classe = models.CharField(max_length=50)  # 1ª Classe, 2ª Classe...
    turno = models.CharField(max_length=20)
    max_alunos = models.PositiveIntegerField(default=40)
    status = models.CharField(max_length=20, choices=[('aberta', 'Aberta'), ('fechada', 'Fechada')], default='aberta')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nome} ({self.classe} - {self.turno})"

class ClassAssignment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    classe = models.ForeignKey(Class, on_delete=models.CASCADE)
    assigned_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('student', 'classe')
