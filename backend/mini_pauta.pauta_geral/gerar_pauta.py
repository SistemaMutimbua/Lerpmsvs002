from .models import PautaGeral, MiniPauta

def gerar_pauta_geral(turma_id, ano_lectivo):
    alunos = MiniPauta.objects.filter(turma_id=turma_id, ano_lectivo=ano_lectivo).values_list('aluno', flat=True).distinct()
    for aluno_id in alunos:
        PautaGeral.objects.update_or_create(
            aluno_id=aluno_id,
            turma_id=turma_id,
            ano_lectivo=ano_lectivo
        )



from .models import PautaGeral

def fechar_pauta_geral_diretor(request, pauta_id):
    pauta = PautaGeral.objects.get(id=pauta_id)
    if request.user.categoria == 'diretor' and not pauta.fechado_diretor:
        pauta.fechado_diretor = True
        pauta.fechado_diretor_por = request.user
        pauta.save()

        # Notificação para admin
        admins = User.objects.filter(categoria='admin')
        criar_notificacao(
            titulo="Pauta Geral Fechada pelo Diretor",
            mensagem=f"A pauta geral da turma {pauta.turma.nome} foi fechada pelo diretor {request.user.nome}.",
            usuarios=admins,
            tipo="alerta"
        )
    return redirect('lista_pautas')


def fechar_pauta_admin(request, pauta_id):
    pauta = PautaGeral.objects.get(id=pauta_id)
    if request.user.categoria == 'admin' and not pauta.fechado_admin:
        justificativa = request.POST.get("justificativa")
        pauta.fechado_admin = True
        pauta.justificativa_admin = justificativa
        pauta.fechado_admin_por = request.user
        pauta.save()

        # Notificação para todos (professores e diretor)
        usuarios = User.objects.filter(categoria__in=['professor','diretor'])
        criar_notificacao(
            titulo="Pauta Geral Fechada pelo Admin",
            mensagem=f"A pauta geral da turma {pauta.turma.nome} foi fechada pelo admin {request.user.nome}.\nJustificativa: {justificativa}",
            usuarios=usuarios,
            tipo="alerta"
        )
    return redirect('lista_pautas')
