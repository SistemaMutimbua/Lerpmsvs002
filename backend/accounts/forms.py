from django import forms
from .models import Usuario

class CadastroUsuarioForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput, label="Senha")

    class Meta:
        model = Usuario
        fields = ["nome", "email", "perfil", "password"]


class ValidacaoCodigoForm(forms.Form):
    codigo_acesso = forms.CharField(max_length=6, label="Código de Acesso")
