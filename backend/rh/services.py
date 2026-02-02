from django.utils import timezone
from auditoria.services import registrar_auditoria
from notificacoes.services import notificar
from datetime import date
from decimal import Decimal
from rh.models import Presenca
from rh.models import FolhaPagamento, Funcionario, Contrato, Presenca
from django.db.models import Sum
from auditoria.services import auditar
from finance.models import CashOut


def encerrar_contrato(contrato, usuario, ip):
    contrato.ativo = False
    contrato.save()

    auditar(
        usuario=usuario,
        acao="ENCERRAMENTO_CONTRATO",
        alvo=f"Contrato {contrato.id}",
        detalhes={
            "funcionario": contrato.funcionario.nome,
            "data_fim": str(contrato.data_fim)
        },
        ip=ip
    )


def gerar_saida_financeira_folha(folha, usuario, ip):
    if folha.fechada is False:
        raise ValueError("Folha não fechada")

    CashOut.objects.create(
        funcionario=folha.funcionario,
        origem='RH',
        referencia=f"FOLHA-{folha.ano}-{folha.mes}",
        valor=folha.total_liquido,
        autorizado_por=usuario,
        justificativa="Pagamento salarial"
    )

    auditar(
        usuario=usuario,
        acao="GERAR_SAIDA_RH",
        alvo=f"Folha {folha.id}",
        detalhes={
            "valor": str(folha.total_liquido)
        },
        ip=ip
    )


def gerar_relatorio_salarial(mes, ano):
    folhas = FolhaPagamento.objects.filter(
        mes=mes, ano=ano, fechada=True
    )

    total = folhas.aggregate(
        Sum('total_liquido')
    )['total_liquido__sum'] or 0

    return {
        "periodo": f"{mes}/{ano}",
        "total_funcionarios": folhas.count(),
        "total_pago": total,
        "dados": folhas
    }


def cadastrar_funcionario(funcionario, usuario_logado):
    funcionario.save()

    registrar_auditoria(
        usuario=usuario_logado,
        acao="CADASTRO_FUNCIONARIO",
        descricao=f"Funcionário {funcionario.usuario.get_full_name()} cadastrado"
    )

    notificar(
        titulo="Novo Funcionário",
        mensagem=f"{funcionario.usuario.get_full_name()} foi cadastrado no sistema.",
        perfil_destino="ADMIN"
    )




def resumo_rh(mes, ano):
    funcionarios = Funcionario.objects.filter(ativo=True)

    custo_total = FolhaPagamento.objects.filter(
        mes=mes, ano=ano
    ).aggregate(Sum('total_liquido'))['total_liquido__sum'] or 0

    contratos_expirados = Contrato.objects.filter(
        ativo=False
    ).count()

    faltas = Presenca.objects.filter(
        presente=False,
        data__month=mes,
        data__year=ano
    ).count()

    return {
        'funcionarios': funcionarios.count(),
        'contratos_expirados': contratos_expirados,
        'custo_total': custo_total,
        'faltas': faltas
    }


def calcular_descontos(funcionario, mes, ano):
    """
    Calcula descontos com base em faltas e atrasos
    """
    presencas = Presenca.objects.filter(
        funcionario=funcionario,
        data__month=mes,
        data__year=ano
    )

    desconto_total = Decimal('0.00')
    salario_diario = funcionario.salario_base / Decimal(22)  # média legal

    for p in presencas:
        if not p.presente:
            desconto_total += salario_diario
        elif p.minutos_atraso > 10:
            desconto_total += salario_diario * Decimal('0.10')

    return desconto_total

def aprovar_ferias(ferias, usuario):
    ferias.aprovado = True
    ferias.aprovado_por = usuario
    ferias.aprovado_em = timezone.now()
    ferias.save()

    registrar_auditoria(
        usuario=usuario,
        acao="APROVACAO_FERIAS",
        descricao=f"Férias aprovadas para {ferias.funcionario.usuario.get_full_name()}"
    )

    notificar(
        titulo="Férias Aprovadas",
        mensagem="Suas férias foram aprovadas.",
        usuario_destino=ferias.funcionario.usuario
    )


def registar_presenca(funcionario, presente=True, minutos_atraso=0):
    """
    Regista presença diária de um funcionário
    """
    presenca, created = Presenca.objects.get_or_create(
        funcionario=funcionario,
        data=date.today(),
        defaults={
            'presente': presente,
            'minutos_atraso': minutos_atraso
        }
    )

    if not created:
        presenca.presente = presente
        presenca.minutos_atraso = minutos_atraso
        presenca.save()

    return presenca




def gerar_folha_mensal(mes, ano):
    """
    Gera folha de pagamento para todos funcionários ativos
    """
    funcionarios = Funcionario.objects.filter(ativo=True)

    for funcionario in funcionarios:
        contrato_ativo = Contrato.objects.filter(
            funcionario=funcionario,
            ativo=True
        ).exists()

        if not contrato_ativo:
            continue  # regra forte

        if FolhaPagamento.objects.filter(
            funcionario=funcionario,
            mes=mes,
            ano=ano
        ).exists():
            continue

        descontos = calcular_descontos(funcionario, mes, ano)

        total = funcionario.salario_base - descontos

        FolhaPagamento.objects.create(
            funcionario=funcionario,
            mes=mes,
            ano=ano,
            salario_base=funcionario.salario_base,
            descontos=descontos,
            bonus=Decimal('0.00'),
            total_liquido=total
        )


def gerar_folha_pagamento(funcionario, mes, ano, usuario):
    salario = funcionario.salario_base

    folha = FolhaPagamento.objects.create(
        funcionario=funcionario,
        mes=mes,
        ano=ano,
        salario_base=salario,
        descontos=0,
        bonus=0,
        total_liquido=salario
    )

    Invoice.objects.create(
        aluno=None,
        funcionario=funcionario,
        tipo='SALARIO',
        referencia=f"{ano}-{mes:02d}",
        valor=folha.total_liquido,
        status='PENDENTE',
        criado_por=usuario
    )

    registrar_auditoria(
        usuario=usuario,
        acao="GERACAO_FOLHA",
        descricao=f"Folha salarial {mes}/{ano} - {funcionario.usuario.get_full_name()}"
    )

    return folha
