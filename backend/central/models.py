class Escola(models.Model):
    uuid = models.UUIDField(default=uuid.uuid4, unique=True)
    nome = models.CharField(max_length=150)
    nuit = models.CharField(max_length=30)
    plano = models.CharField(
        max_length=10,
        choices=[('STANDARD','Standard'), ('GOLDEN','Golden')]
    )

    ativa = models.BooleanField(default=True)
    ultima_sincronizacao = models.DateTimeField(null=True, blank=True)
    licenca_expira_em = models.DateTimeField()

    status = models.CharField(
        max_length=20,
        choices=[('OK','OK'), ('ALERTA','Alerta'), ('BLOQUEADA','Bloqueada')]
    )
