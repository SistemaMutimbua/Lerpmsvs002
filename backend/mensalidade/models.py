from django.db import models
import uuid
from students.models import Student
from classes.models import Class
from django.utils import timezone

class Matricula(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    aluno = models.ForeignKey(Student, on_delete=models.CASCADE)
    turma = models.ForeignKey(Class, on_delete=models.CASCADE)
    ano_lectivo = models.CharField(max_length=10)
    matriculado_em = models.DateTimeField(auto_now_add=True)
    concluido = models.BooleanField(default=False)  # marca quando aluno termina 12ª classe

    def __str__(self):
        return f"{self.aluno.nome} - {self.turma.nome} ({self.ano_lectivo})"
