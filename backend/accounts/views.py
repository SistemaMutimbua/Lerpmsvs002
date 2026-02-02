from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .models import Usuario
from .forms import CadastroUsuarioForm, ValidacaoCodigoForm

# ===========================
# AUTOCADASTRO DO USUÁRIO
# ===========================
def cadastro_usuario(request):
    if request.method == "POST":
        form = CadastroUsuarioForm(request.POST)
        if form.is_valid():
            usuario = form.save(commit=False)
            usuario.set_password(form.cleaned_data["password"])
            usuario.aprovado = False
            usuario.salvar_codigo_acesso()
            usuario.save()

            # Envio de mensagem ao admin (simples, pode integrar painel depois)
            messages.success(request, "Cadastro submetido. Aguarde aprovação do admin.")
            return redirect("login")
    else:
        form = CadastroUsuarioForm()
    return render(request, "usuarios/cadastro.html", {"form": form})


# ===========================
# PAINEL DE APROVAÇÃO DO ADMIN
# ===========================
def aprovar_usuarios(request):
    if not request.user.is_staff:
        messages.error(request, "Acesso negado")
        return redirect("login")

    pendentes = Usuario.objects.filter(aprovado=False)
    if request.method == "POST":
        user_id = request.POST.get("usuario_id")
        acao = request.POST.get("acao")
        usuario = get_object_or_404(Usuario, id=user_id)
        if acao == "aprovar":
            usuario.aprovado = True
            usuario.salvar_codigo_acesso()
            usuario.save()
            # Enviar código de acesso por e-mail
            send_mail(
                "Seu acesso ao LERP foi aprovado",
                f"Olá {usuario.nome}, seu código de acesso é {usuario.codigo_acesso}",
                settings.DEFAULT_FROM_EMAIL,
                [usuario.email],
            )
        elif acao == "negar":
            usuario.delete()
    return render(request, "usuarios/aprovacao.html", {"pendentes": pendentes})


# ===========================
# VALIDAR CÓDIGO DE ACESSO
# ===========================
def validar_codigo(request):
    if request.method == "POST":
        form = ValidacaoCodigoForm(request.POST)
        if form.is_valid():
            codigo = form.cleaned_data["codigo_acesso"]
            usuario = request.user
            if usuario.codigo_acesso == codigo:
                messages.success(request, f"Bem-vindo {usuario.nome} ({usuario.perfil})")
                return redirect("dashboard")
            else:
                messages.error(request, "Código incorreto")
    else:
        form = ValidacaoCodigoForm()
    return render(request, "usuarios/validar_codigo.html", {"form": form})
