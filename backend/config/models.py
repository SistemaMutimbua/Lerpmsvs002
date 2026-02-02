from django.db import models
import uuid

class GlobalConfig(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    # Multas
    multa_ativa = models.BooleanField(default=False)
    tipo_multa = models.CharField(max_length=20, choices=[('PERCENTUAL','Percentual'), ('DIARIA','Diária')], default='PERCENTUAL')
    valor_percentual = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    valor_diario = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    data_limite_multa = models.DateField(null=True, blank=True)

    # Mensalidades por classe e regime
    mensalidades = models.JSONField(default=dict)  
    # Exemplo:
    # {
    #   "1_normal": 3500,
    #   "1_integrado": 3800,
    #   "2_normal": 4000,
    #   ...
    # }

    atualizado_em = models.DateTimeField(auto_now=True)

    def __str__(self):
        return "Configurações Globais"
