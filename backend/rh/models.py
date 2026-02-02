from django.db import models
from django.contrib.auth.models import User
import uuid

# ----------------------------
# Departamento e Cargo
# ----------------------------
class Departamento(models.Model):
    nome = models.CharField(max_length=100, unique=True)
    descricao = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nome

class Cargo(models.Model):
    nome = models.CharField(max_length=100)
    departamento = models.ForeignKey(Departamento, on_delete=models.CASCADE)
    salario_base = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.nome} - {self.departamento.nome}"

# ----------------------------

class Funcionario(models.Model):
    PERFIL_CHOICES = (
        ('SECRETARIO', 'Secretário'),
        ('PROFESSOR', 'Professor'),
        ('DIRECTOR_PED', 'Director Pedagógico'),
        ('ADMIN', 'Administrador'),
    )

    usuario = models.OneToOneField(
        'accounts.User',
        on_delete=models.CASCADE
    )

    perfil = models.CharField(max_length=20, choices=PERFIL_CHOICES)
    salario_base = models.DecimalField(max_digits=10, decimal_places=2)
    ativo = models.BooleanField(default=True)

    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.usuario.get_full_name()

# ----------------------------
# Contratos
# ----------------------------
# rh/models/contrato.py
class Contrato(models.Model):
    funcionario = models.ForeignKey(Funcionario, on_delete=models.CASCADE)

    data_inicio = models.DateField()
    data_fim = models.DateField(null=True, blank=True)

    tipo = models.CharField(
        max_length=20,
        choices=(
            ('EFETIVO', 'Efetivo'),
            ('TEMPORARIO', 'Temporário'),
        )
    )

    ativo = models.BooleanField(default=True)

    criado_em = models.DateTimeField(auto_now_add=True)



class Presenca(models.Model):
    funcionario = models.ForeignKey(Funcionario, on_delete=models.CASCADE)
    data = models.DateField()

    presente = models.BooleanField(default=True)
    minutos_atraso = models.PositiveIntegerField(default=0)

    class Meta:
        unique_together = ('funcionario', 'data')

# ----------------------------

# ----------------------------
# rh/models/folha_pagamento.py
class FolhaPagamento(models.Model):
    funcionario = models.ForeignKey(Funcionario, on_delete=models.CASCADE)

    mes = models.PositiveIntegerField()
    ano = models.PositiveIntegerField()

    salario_base = models.DecimalField(max_digits=10, decimal_places=2)
    descontos = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    bonus = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    total_liquido = models.DecimalField(max_digits=10, decimal_places=2)

    fechada = models.BooleanField(default=False)

    criado_em = models.DateTimeField(auto_now_add=True)

# ----------------------------
# Férias
# ----------------------------
class Ferias(models.Model):
    funcionario = models.ForeignKey(Funcionario, on_delete=models.CASCADE)
    inicio = models.DateField()
    fim = models.DateField()
    aprovado = models.BooleanField(default=False)
    aprovado_por = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL)
    criado_em = models.DateTimeField(auto_now_add=True)
