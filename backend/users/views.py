from django.shortcuts import render, redirect
from .forms import UserSignupForm
from django.contrib import messages
from django.contrib.auth.models import User
from django.core.mail import send_mail
import random, string

def signup_request(request):
    if request.method == 'POST':
        form = UserSignupForm(request.POST)
        if form.is_valid():
            request.session['pending_user'] = form.cleaned_data
            messages.info(request, "Seu pedido foi enviado para aprovação do admin.")
            return redirect('users:signup')
    else:
        form = UserSignupForm()
    return render(request, 'users/signup.html', {'form': form})

@login_required
def aprovar_usuario(request, user_id):
    pending = request.session.get('pending_user')
    if not pending:
        messages.error(request, "Nenhum pedido pendente.")
        return redirect('admin:dashboard')

    codigo_6digitos = ''.join(random.choices(string.digits, k=6))
    # Criar usuário inativo e enviar email
    user = User.objects.create_user(
        username=pending['email'],
        email=pending['email'],
        first_name=pending['nome'],
        is_active=False
    )
    user.profile.perfil = pending['perfil']  # perfil personalizado no model Profile
    user.profile.codigo_acesso = codigo_6digitos
    user.save()

    send_mail(
        subject="Acesso aprovado",
        message=f"Seu acesso foi aprovado. Código de verificação: {codigo_6digitos}",
        from_email="no-reply@lerp.com",
        recipient_list=[user.email]
    )

    messages.success(request, f"Acesso aprovado. Código enviado para {user.email}")
    return redirect('admin:dashboard')
