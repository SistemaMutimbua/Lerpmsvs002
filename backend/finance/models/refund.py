from django.db import models
import uuid

class Refund(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    pagamento = models.OneToOneField(
        'finance.Payment',
        on_delete=models.PROTECT
    )

    usuario = models.ForeignKey(
        'accounts.User',
        on_delete=models.PROTECT
    )

    justificativa = models.TextField()
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Extorno {self.pagamento}"
