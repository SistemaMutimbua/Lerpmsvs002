from django import forms
from .models import Turma

class TurmaForm(forms.ModelForm):
    class Meta:
        model = Turma
        fields = ["codigo", "nome", "classe", "turno", "max_alunos", "status"]
