from modulos.notas.models import Nota
from .models import MiniPauta
from datetime import datetime
from .utils import criar_notificacao


def gerar_mini_pautas(turma_id, ano_lectivo):
    notas = Nota.objects.filter(disciplina__turma_id=turma_id)
    for nota in notas:
        MiniPauta.objects.update_or_create(
            aluno=nota.aluno,
            disciplina=nota.disciplina.nome,
            turma=nota.disciplina.turma,
            ano_lectivo=ano_lectivo,
            defaults={"nota": nota.valor, "criado_em": datetime.now()}
        )



def fechar_mini_pauta(request, mini_pauta_id):
    mini_pauta = MiniPauta.objects.get(id=mini_pauta_id)
    if mini_pauta.editavel and request.user.categoria == 'professor':
        mini_pauta.editavel = False
        mini_pauta.fechado_por = request.user
        mini_pauta.save()

        # Notificação automática para diretor
        diretores = User.objects.filter(categoria='diretor')
        criar_notificacao(
            titulo="Mini Pauta Fechada",
            mensagem=f"A mini pauta do aluno {mini_pauta.aluno.nome} {mini_pauta.aluno.sobrenome} foi fechada pelo professor {request.user.nome}.",
            usuarios=diretores,
            tipo="alerta"
        )

    return redirect('lista_mini_pautas')
