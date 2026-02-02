from django.db import models
from modulos.alunos.models import Aluno
from modulos.disciplinas.models import Disciplina
from modulos.usuarios.models import Usuario

class Nota(models.Model):
    aluno = models.ForeignKey(Aluno, on_delete=models.CASCADE)
    disciplina = models.ForeignKey(Disciplina, on_delete=models.CASCADE)
    professor = models.ForeignKey(Usuario, on_delete=models.SET_NULL, null=True, blank=True)
    valor = models.DecimalField(max_digits=5, decimal_places=2)
    data_lancamento = models.DateTimeField(auto_now_add=True)
    observacao = models.TextField(blank=True, null=True)

    # Controle de auditoria e bloqueio
    EDITAVEL_CHOICES = [
        ("sim", "Sim"),
        ("nao", "Não"),
    ]
    editavel = models.CharField(max_length=3, choices=EDITAVEL_CHOICES, default="sim")
    fechado_professor = models.BooleanField(default=False)  # professor já fechou
    fechado_diretor = models.BooleanField(default=False)    # diretor pedagógico já fechou
    fechado_admin = models.BooleanField(default=False)      # admin fechou, justificado

    def __str__(self):
        return f"{self.aluno.nome} - {self.disciplina.nome} : {self.valor}"
