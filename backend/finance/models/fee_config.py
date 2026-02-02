from django.db import models
import uuid

class FeeConfig(models.Model):
    REGIME_CHOICES = (
        ('NORMAL', 'Normal'),
        ('INTEGRADO', 'Integrado'),
    )

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    classe = models.PositiveSmallIntegerField()  # 1 a 12
    regime = models.CharField(max_length=10, choices=REGIME_CHOICES)

    valor_mensalidade = models.DecimalField(max_digits=10, decimal_places=2)
    valor_inscricao = models.DecimalField(max_digits=10, decimal_places=2)
    valor_matricula = models.DecimalField(max_digits=10, decimal_places=2)

    ativo = models.BooleanField(default=True)

    class Meta:
        unique_together = ('classe', 'regime')

    def __str__(self):
        return f"{self.classe}ª Classe - {self.regime}"
