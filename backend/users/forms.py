from django import forms
from django.contrib.auth.models import User

class UserSignupForm(forms.Form):
    nome = forms.CharField(max_length=150)
    email = forms.EmailField()
    perfil = forms.ChoiceField(choices=[
        ('SECRETARIO', 'Secretário'),
        ('PROFESSOR', 'Professor'),
        ('DIRETOR_PEDAGOGICO', 'Diretor Pedagógico'),
    ])

    def clean_email(self):
        email = self.cleaned_data['email']
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Email já cadastrado")
        return email
