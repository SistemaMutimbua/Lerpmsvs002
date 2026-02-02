from django.db import models
import uuid

class Receipt(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    payment = models.OneToOneField(
        'finance.Payment',
        on_delete=models.PROTECT
    )

    numero = models.CharField(max_length=30, unique=True)
    emitido_em = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if self.pk:
            raise Exception("Recibo não pode ser alterado.")
        super().save(*args, **kwargs)
