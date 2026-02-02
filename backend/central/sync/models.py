class SyncQueue(models.Model):
    modulo = models.CharField(max_length=50)
    registro_id = models.UUIDField()
    status = models.CharField(
        max_length=10,
        choices=[('PENDENTE','Pendente'),('ENVIADO','Enviado'),('ERRO','Erro')]
    )
    tentativas = models.IntegerField(default=0)
