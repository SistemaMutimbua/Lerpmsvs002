from .models import Notificacao
from django.contrib.auth.models import User

def criar_notificacao(titulo, mensagem, usuarios=None, tipo="info"):
    """Cria notificações para usuários específicos ou todos se usuarios=None"""
    if usuarios:
        for user in usuarios:
            Notificacao.objects.create(titulo=titulo, mensagem=mensagem, usuario=user, tipo=tipo)
    else:
        Notificacao.objects.create(titulo=titulo, mensagem=mensagem, usuario=None, tipo=tipo)


# Funções específicas para eventos do sistema
def notificacao_mensalidade(aluno, valor, ano_mes):
    """Notifica secretaria e admin sobre nova mensalidade"""
    usuarios = User.objects.filter(categoria__in=['secretario', 'admin'])
    criar_notificacao(
        titulo=f"Nova Mensalidade: {aluno.nome} {aluno.sobrenome}",
        mensagem=f"Foi gerada uma nova mensalidade no valor de {valor} para o mês {ano_mes}.",
        usuarios=usuarios,
        tipo="alerta"
    )

def notificacao_multa(aluno, valor, motivo):
    """Notifica secretaria e admin sobre multa aplicada"""
    usuarios = User.objects.filter(categoria__in=['secretario', 'admin'])
    criar_notificacao(
        titulo=f"Multa aplicada: {aluno.nome} {aluno.sobrenome}",
        mensagem=f"Multa de {valor} aplicada. Motivo: {motivo}.",
        usuarios=usuarios,
        tipo="alerta"
    )

def notificacao_documento(aluno, tipo_doc, usuario=None):
    """Notifica o aluno e perfis relevantes que documento foi gerado"""
    destinatarios = []
    if usuario:
        destinatarios.append(usuario)
    # Sempre notificar aluno e secretaria
    from django.contrib.auth.models import User
    alunos_user = User.objects.filter(email=aluno.email)
    secretarios = User.objects.filter(categoria='secretario')
    destinatarios.extend(list(alunos_user) + list(secretarios))
    criar_notificacao(
        titulo=f"{tipo_doc} gerado",
        mensagem=f"O documento {tipo_doc} de {aluno.nome} {aluno.sobrenome} foi gerado com sucesso.",
        usuarios=destinatarios,
        tipo="info"
    )
