from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from .models import MiniPauta, PautaGeral
from modulos.usuarios.models import Usuario
from datetime import datetime
from django.shortcuts import render


# ===========================
# FECHAR MINI PAUTA (Professor)
# ===========================
def fechar_mini_pauta(request, mini_pauta_id):
    mp = get_object_or_404(MiniPauta, id=mini_pauta_id)

    if not mp.editavel:
        messages.warning(request, "Mini pauta já está fechada!")
        return redirect("lista_mini_pautas")

    mp.editavel = False
    mp.ultima_alteracao_por = request.user
    mp.ultima_alteracao_em = datetime.now()
    mp.justificativa = f"Fechamento pelo professor {request.user.nome}"
    mp.save()
    messages.success(request, "Mini pauta fechada com sucesso!")
    return redirect("lista_mini_pautas")

# ===========================
# FECHAR PAUTA GERAL (Diretor)
# ===========================
def fechar_pauta_geral_diretor(request, pauta_id):
    pauta = get_object_or_404(PautaGeral, id=pauta_id)

    if pauta.fechado_diretor:
        messages.warning(request, "Pauta já fechada pelo diretor!")
        return redirect("lista_pautas")

    # Só fecha se professor já fechou todas mini pautas do aluno
    mini_pautas = MiniPauta.objects.filter(aluno=pauta.aluno, turma=pauta.turma, ano_lectivo=pauta.ano_lectivo)
    if any(mp.editavel for mp in mini_pautas):
        messages.error(request, "Todas mini pautas do aluno devem ser fechadas pelo professor antes de fechar a pauta geral.")
        return redirect("lista_pautas")

    pauta.fechado_diretor = True
    pauta.ultima_alteracao_por = request.user
    pauta.ultima_alteracao_em = datetime.now()
    pauta.justificativa = f"Fechamento pelo diretor {request.user.nome}"
    pauta.save()

    messages.success(request, "Pauta geral fechada pelo diretor pedagógico!")
    return redirect("lista_pautas")

# ===========================
# FECHAR PAUTA ADMIN (com justificativa obrigatória)
# ===========================
def fechar_pauta_admin(request, pauta_id):
    pauta = get_object_or_404(PautaGeral, id=pauta_id)

    justificativa = request.POST.get("justificativa")
    if not justificativa:
        messages.error(request, "Justificativa obrigatória para fechamento pelo admin!")
        return redirect("lista_pautas")

    pauta.fechado_admin = True
    pauta.ultima_alteracao_por = request.user
    pauta.ultima_alteracao_em = datetime.now()
    pauta.justificativa = f"Admin: {justificativa}"
    pauta.save()

    messages.success(request, "Pauta geral fechada pelo admin!")
    return redirect("lista_pautas")

def lista_mini_pautas(request):
    mini_pautas = MiniPauta.objects.all()
    return render(request, 'mini_pautas/lista_mini_pautas.html', {'mini_pautas': mini_pautas})

def lista_pautas(request):
    pautas = PautaGeral.objects.all()
    return render(request, 'pautas/lista_pautas.html', {'pautas': pautas})
