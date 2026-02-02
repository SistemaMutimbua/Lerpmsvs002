from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Turma
from .forms import TurmaForm
from modulos.alunos.models import Aluno

# ===========================
# NOVA TURMA
# ===========================
def nova_turma(request):
    if request.method == "POST":
        form = TurmaForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Turma criada com sucesso!")
            return redirect("lista_turmas")
    else:
        form = TurmaForm()
    return render(request, "turmas/nova_turma.html", {"form": form})

# ===========================
# LISTAR TURMAS
# ===========================
def lista_turmas(request):
    turmas = Turma.objects.all()
    return render(request, "turmas/lista_turmas.html", {"turmas": turmas})

# ===========================
# ATRIBUIR ALUNO À TURMA
# ===========================
def atribuir_aluno_turma(aluno_id, turma_id):
    aluno = get_object_or_404(Aluno, id=aluno_id)
    turma = get_object_or_404(Turma, id=turma_id)
    
    if turma.capacidade_disponivel <= 0:
        return False  # turma cheia

    aluno.turma = turma
    aluno.classe_pretendida = turma.classe
    aluno.turno = turma.turno
    aluno.save()
    return True

# ===========================
# DETALHES DA TURMA
# ===========================
def detalhes_turma(request, turma_id):
    turma = get_object_or_404(Turma, id=turma_id)
    alunos = turma.aluno_set.all()
    return render(request, "turmas/detalhes_turma.html", {"turma": turma, "alunos": alunos})
