from django.db import models
import uuid
from django.conf import settings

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
    aluno = models.ForeignKey('students.Student', on_delete=models.CASCADE, related_name='invoices')
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    referencia = models.CharField(max_length=50)
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='PENDENTE')

    # Auditoria
    criado_por = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL, related_name='invoices_criadas')
    confirmado_por = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL, related_name='invoices_confirmadas')
    extornado_por = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL, related_name='invoices_extornadas')
    justificativa_extorno = models.TextField(blank=True, null=True)

    # PDF único
    arquivo = models.FileField(upload_to='documents/', blank=True, null=True)

    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-criado_em']

    def __str__(self):
        return f"{self.aluno} - {self.tipo} ({self.referencia}) - {self.status}"
