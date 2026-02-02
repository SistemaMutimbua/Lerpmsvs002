from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from .models import Funcionario, FolhaPagamento, Ferias
from .forms import FuncionarioForm, FeriasForm
from django.utils import timezone

@login_required
def lista_funcionarios(request):
    funcionarios = Funcionario.objects.all()
    return render(request, 'rh/lista_funcionarios.html', {'funcionarios': funcionarios})

@login_required
def novo_funcionario(request):
    if request.method == 'POST':
        form = FuncionarioForm(request.POST)
        if form.is_valid():
            funcionario = form.save()
            messages.success(request, f"Funcionário {funcionario.usuario.get_full_name()} cadastrado com sucesso!")
            return redirect('rh:lista_funcionarios')
    else:
        form = FuncionarioForm()
    return render(request, 'rh/novo_funcionario.html', {'form': form})

@login_required
def folha_pagamento(request):
    folhas = FolhaPagamento.objects.all()
    return render(request, 'rh/folha_pagamento.html', {'folhas': folhas})

@login_required
def ferias(request):
    ferias_list = Ferias.objects.all()
    return render(request, 'rh/ferias.html', {'ferias_list': ferias_list})

@login_required
def relatorios_rh(request):
    # Aqui você pode gerar relatórios detalhados
    funcionarios = Funcionario.objects.all()
    return render(request, 'rh/relatorios.html', {'funcionarios': funcionarios})
