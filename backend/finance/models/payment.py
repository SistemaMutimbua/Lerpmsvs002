from django.db import models
import uuid

class Payment(models.Model):
    METODO_CHOICES = (
        ('MPESA', 'M-Pesa'),
        ('EMOLA', 'E-Mola'),
        ('BANCO', 'Banco'),
        ('POS', 'POS'),
        ('CASH', 'Cash'),
    )

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    invoice = models.ForeignKey(
        'finance.Invoice',
        on_delete=models.PROTECT
    )

    caixa = models.ForeignKey(
        'finance.CashBox',
        on_delete=models.PROTECT
    )

    metodo = models.CharField(max_length=10, choices=METODO_CHOICES)
    valor = models.DecimalField(max_digits=10, decimal_places=2)

    pago_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Pagamento {self.invoice}"
