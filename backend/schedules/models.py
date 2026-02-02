from django.db import models
from django.core.exceptions import ValidationError
from datetime import timedelta
import uuid

class Schedule(models.Model):
    DIAS_SEMANA = (
        ('SEG', 'Segunda-feira'),
        ('TER', 'Terça-feira'),
        ('QUA', 'Quarta-feira'),
        ('QUI', 'Quinta-feira'),
        ('SEX', 'Sexta-feira'),
        ('SAB', 'Sábado'),
    )

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    escola = models.ForeignKey(
        'schools.School',
        on_delete=models.CASCADE
    )

    turma = models.ForeignKey(
        'pedagogy.ClassRoom',
        on_delete=models.CASCADE
    )

    disciplina = models.ForeignKey(
        'pedagogy.Subject',
        on_delete=models.PROTECT
    )

    professor = models.ForeignKey(
        'staff.Teacher',
        on_delete=models.PROTECT
    )

    dia_semana = models.CharField(max_length=3, choices=DIAS_SEMANA)

    hora_inicio = models.TimeField()
    hora_fim = models.TimeField()

    sala = models.CharField(max_length=50, blank=True, null=True)

    ativo = models.BooleanField(default=True)

    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['dia_semana', 'hora_inicio']
        unique_together = ('turma', 'dia_semana', 'hora_inicio')

    def clean(self):
        # 1️⃣ Hora inválida
        if self.hora_inicio >= self.hora_fim:
            raise ValidationError("Hora de início deve ser menor que a hora de fim.")

        # 2️⃣ Conflito de horário do professor
        conflitos = Schedule.objects.filter(
            professor=self.professor,
            dia_semana=self.dia_semana
        ).exclude(id=self.id)

        for h in conflitos:
            if self.hora_inicio < h.hora_fim and self.hora_fim > h.hora_inicio:
                raise ValidationError(
                    f"Conflito: o professor já tem aula das {h.hora_inicio} às {h.hora_fim}."
                )

            # 3️⃣ Regra dos 5 minutos de descanso
            intervalo_minimo = timedelta(minutes=5)

            if abs(
                timedelta(
                    hours=self.hora_inicio.hour,
                    minutes=self.hora_inicio.minute
                ) -
                timedelta(
                    hours=h.hora_fim.hour,
                    minutes=h.hora_fim.minute
                )
            ) < intervalo_minimo:
                raise ValidationError(
                    "Violação: o professor precisa de pelo menos 5 minutos de descanso."
                )

        super().clean()

    def save(self, *args, **kwargs):
        self.full_clean()  # força validação sempre
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.turma} - {self.disciplina} ({self.dia_semana})"
