from django.db import models
import uuid

class Student(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    codigo = models.CharField(max_length=10, unique=True)
    nome = models.CharField(max_length=150)
    sobrenome = models.CharField(max_length=150)
    sexo = models.CharField(max_length=10, choices=[('M', 'Masculino'), ('F', 'Feminino')])
    data_nascimento = models.DateField(null=True, blank=True)
    idade = models.PositiveIntegerField(null=True, blank=True)
    endereco = models.TextField(blank=True)
    residencia = models.TextField(blank=True)
    nacionalidade = models.CharField(max_length=50, blank=True)
    contacto = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    telefone = models.CharField(max_length=20, blank=True)
    foto = models.ImageField(upload_to='students/', blank=True, null=True)
    doenca = models.CharField(max_length=100, blank=True)
    cardio = models.CharField(max_length=100, blank=True)
    alergias = models.CharField(max_length=100, blank=True)
    ultima_classe = models.CharField(max_length=50, blank=True)
    escola_anterior = models.CharField(max_length=150, blank=True)
    nota_media = models.DecimalField(max_digits=5, decimal_places=2, null=True, blank=True)
    ano_lectivo = models.CharField(max_length=9, blank=True)
    classe_pretendida = models.CharField(max_length=20, blank=True)
    turno = models.CharField(max_length=20, blank=True)
    nome_do_encarregado = models.CharField(max_length=150, blank=True)
    parentesco = models.CharField(max_length=50, blank=True)
    encarregado_contacto = models.CharField(max_length=20, blank=True)
    encarregado_profissao = models.CharField(max_length=100, blank=True)
    ativo = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    @property
    def regularizado(self):
        return self.ativo

    def __str__(self):
        return f"{self.nome} {self.sobrenome} ({self.codigo})"
