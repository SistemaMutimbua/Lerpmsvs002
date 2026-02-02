from django.db import models
from apps.students.models import Student
from apps.classes.models import Class
from apps.users.models import User

class Discipline(models.Model):
    nome = models.CharField(max_length=50)
    classe = models.ForeignKey(Class, on_delete=models.CASCADE)
    professor = models.ForeignKey(User, limit_choices_to={'role': 'TEACHER'}, on_delete=models.SET_NULL, null=True)

    def __str__(self):
        return f"{self.nome} ({self.classe})"

class Grade(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    discipline = models.ForeignKey(Discipline, on_delete=models.CASCADE)
    nota = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    locked = models.BooleanField(default=False)  # professor não pode alterar após fechamento

    class Meta:
        unique_together = ('student', 'discipline')

class MiniPauta(models.Model):
    classe = models.ForeignKey(Class, on_delete=models.CASCADE)
    disciplina = models.ForeignKey(Discipline, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    locked = models.BooleanField(default=False)

class PautaGeral(models.Model):
    classe = models.ForeignKey(Class, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    locked = models.BooleanField(default=False)
