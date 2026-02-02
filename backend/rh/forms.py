from django import forms
from .models import Funcionario, Ferias

class FuncionarioForm(forms.ModelForm):
    class Meta:
        model = Funcionario
        fields = [
            'usuario',
            'departamento',
            'cargo',
            'data_admissao',
            'salario_base'
        ]


class FeriasForm(forms.ModelForm):
    class Meta:
        model = Ferias
        fields = ['inicio', 'fim']
