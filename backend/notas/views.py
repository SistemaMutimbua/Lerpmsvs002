from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Nota
from .forms import NotaForm
from modulos.usuarios.models import Usuario

# ===========================
# LANÇAMENTO DE NOTAS
# ===========================
def lancar_nota(request, disciplina_id):
    # Apenas professores atribuídos à disciplina podem lançar
    if request.method == "POST":
        form = NotaForm(request.POST)
        if form.is_valid():
            nota = form.save(commit=False)
            nota.professor = request.user
            nota.save()
            messages.success(request, "Nota lançada com sucesso!")
            return redirect("lista_notas", disciplina_id=disciplina_id)
    else:
        form = NotaForm()
    notas = Nota.objects.filter(disciplina_id=disciplina_id)
    return render(request, "notas/lancar_nota.html", {"form": form, "notas": notas})

# ===========================
# LISTA DE NOTAS
# ===========================
def lista_notas(request, disciplina_id):
    notas = Nota.objects.filter(disciplina_id=disciplina_id)
    return render(request, "notas/lista_notas.html", {"notas": notas})

# ===========================
# FECHAR NOTAS PELO PROFESSOR
# ===========================
def fechar_notas_professor(request, disciplina_id):
    notas = Nota.objects.filter(disciplina_id=disciplina_id)
    for nota in notas:
        nota.fechado_professor = True
        nota.editavel = "nao"
        nota.save()
    messages.success(request, "Notas fechadas pelo professor!")
    return redirect("lista_notas", disciplina_id=disciplina_id)

# ===========================
# FECHAR NOTAS PELO DIRETOR PEDAGÓGICO
# ===========================
def fechar_notas_diretor(request, disciplina_id):
    notas = Nota.objects.filter(disciplina_id=disciplina_id)
    for nota in notas:
        if nota.fechado_professor:
            nota.fechado_diretor = True
            nota.editavel = "nao"
            nota.save()
    messages.success(request, "Notas fechadas pelo diretor pedagógico!")
    return redirect("lista_notas", disciplina_id=disciplina_id)
