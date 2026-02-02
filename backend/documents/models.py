class Documento(models.Model):
    codigo = models.UUIDField(default=uuid.uuid4, unique=True)
    aluno = models.ForeignKey('students.Student', on_delete=models.CASCADE)
    tipo = models.CharField(max_length=50)
    criado_em = models.DateTimeField(auto_now_add=True)
