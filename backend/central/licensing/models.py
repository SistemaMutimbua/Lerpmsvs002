class Licenca(models.Model):
    escola = models.OneToOneField('central.Escola', on_delete=models.CASCADE)
    token = models.UUIDField(default=uuid.uuid4)
    valida_ate = models.DateTimeField()
    ativa = models.BooleanField(default=True)
