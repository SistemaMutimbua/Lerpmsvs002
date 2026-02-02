from datetime import date
from finance.models import Invoice

def aplicar_multas(config):
    hoje = date.today()

    pendentes = Invoice.objects.filter(
        tipo='MENSALIDADE',
        status='PENDENTE'
    )

    for mensalidade in pendentes:
        aluno = mensalidade.aluno

        if mensalidade.status != 'PENDENTE':
            continue

        # Multa percentual
        if config.multa_percentual_ativa:
            multa_valor = (
                mensalidade.valor * config.percentual / 100
            )
            Invoice.objects.create(
                aluno=aluno,
                tipo='MULTA',
                referencia=mensalidade.referencia,
                valor=multa_valor
            )

        # Multa diária
        if config.multa_diaria_ativa:
            Invoice.objects.create(
                aluno=aluno,
                tipo='MULTA',
                referencia=mensalidade.referencia,
                valor=config.valor_diario
            )
