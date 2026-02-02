from django.db import models
from modulos.usuarios.models import Usuario
from modulos.alunos.models import Aluno
from modulos.turmas.models import Turma

class MiniPauta(models.Model):
    aluno = models.ForeignKey(Aluno, on_delete=models.CASCADE)
    turma = models.ForeignKey(Turma, on_delete=models.CASCADE)
    disciplina = models.CharField(max_length=150)
    nota = models.DecimalField(max_digits=5, decimal_places=2)
    ano_lectivo = models.CharField(max_length=20)
    criado_em = models.DateTimeField(auto_now_add=True)
    editavel = models.BooleanField(default=True)  # controla edição

    # Auditoria
    ultima_alteracao_por = models.ForeignKey(Usuario, null=True, blank=True, on_delete=models.SET_NULL)
    ultima_alteracao_em = models.DateTimeField(auto_now=True)
    justificativa = models.TextField(blank=True, null=True)

    class Meta:
        unique_together = ('aluno', 'disciplina', 'ano_lectivo')

class PautaGeral(models.Model):
    aluno = models.ForeignKey(Aluno, on_delete=models.CASCADE)
    turma = models.ForeignKey(Turma, on_delete=models.CASCADE)
    ano_lectivo = models.CharField(max_length=20)
    criado_em = models.DateTimeField(auto_now_add=True)
    fechado_professor = models.BooleanField(default=False)
    fechado_diretor = models.BooleanField(default=False)
    fechado_admin = models.BooleanField(default=False)

    # Auditoria
    ultima_alteracao_por = models.ForeignKey(Usuario, null=True, blank=True, on_delete=models.SET_NULL, related_name="pauta_ultima_alteracao")
    ultima_alteracao_em = models.DateTimeField(auto_now=True)
    justificativa = models.TextField(blank=True, null=True)

