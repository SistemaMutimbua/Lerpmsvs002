from django.db import models
import uuid
from django.contrib.auth import get_user_model
from django.utils import timezone

User = get_user_model()

class FinancialService(models.Model):
    SERVICO_CHOICES = [
        ('BOLETIM', 'Boletim'),
        ('DECLARACAO_NOTAS', 'Declaração de Notas'),
        ('CERTIFICADO', 'Certificado'),
    ]
    nome = models.CharField(max_length=50, choices=SERVICO_CHOICES, unique=True)
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    ativo = models.BooleanField(default=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.get_nome_display()} - {self.valor}"


class Invoice(models.Model):
    TIPO_CHOICES = (
        ('INSCRICAO', 'Inscrição'),
        ('MATRICULA', 'Matrícula'),
        ('MENSALIDADE', 'Mensalidade'),
        ('MULTA', 'Multa'),
        ('DOCUMENTO', 'Documento'),
    )

    STATUS_CHOICES = (
        ('PENDENTE', 'Pendente'),
        ('PAGO', 'Pago'),
        ('EXTORNADO', 'Extornado'),
    )

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    aluno = models.ForeignKey('students.Student', on_delete=models.CASCADE)
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    referencia = models.CharField(max_length=30)  # ex: 2026-02 ou DOC-2026-UUID
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='PENDENTE')
    criado_em = models.DateTimeField(auto_now_add=True)
    criado_por = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    justificativa_extorno = models.TextField(blank=True, null=True)  # obrigatório se extornado

    class Meta:
        ordering = ['-criado_em']

    def __str__(self):
        return f"{self.aluno} - {self.tipo} ({self.referencia})"
