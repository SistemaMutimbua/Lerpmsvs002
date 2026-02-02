from django.db import models
import uuid

class StudentFinance(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    aluno = models.OneToOneField(
        'students.Student',
        on_delete=models.CASCADE
    )

    classe = models.PositiveSmallIntegerField()
    regime = models.CharField(max_length=10)

    ativo = models.BooleanField(default=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Financeiro - {self.aluno}"
