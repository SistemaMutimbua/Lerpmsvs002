from django.db import models
import uuid
from classes.models import Class, Subject
from users.models import User

class Timetable(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    turma = models.ForeignKey(Class, on_delete=models.CASCADE)
    disciplina = models.ForeignKey(Subject, on_delete=models.CASCADE)
    professor = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'perfil':'PROFESSOR'})
    dia_semana = models.CharField(max_length=10)  # ex: Segunda, Terça
    hora_inicio = models.TimeField()
    hora_fim = models.TimeField()

    class Meta:
        unique_together = ('professor', 'dia_semana', 'hora_inicio', 'hora_fim')  # evita conflitos de professor
        ordering = ['dia_semana', 'hora_inicio']

    def __str__(self):
        return f"{self.turma.nome} - {self.disciplina.nome} - {self.professor.nome} ({self.dia_semana})"
