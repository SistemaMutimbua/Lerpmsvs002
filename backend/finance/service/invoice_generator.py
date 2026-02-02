from datetime import date
from finance.models import Invoice, FeeConfig

def gerar_matricula_anual(aluno, ano_letivo):
    existe = Invoice.objects.filter(
        aluno=aluno,
        tipo='MATRICULA',
        referencia=ano_letivo
    ).exists()

    if existe:
        return

    config = FeeConfig.objects.filter(
        classe=aluno.classe,
        regime=aluno.regime,
        ativo=True
    ).first()

    if not config:
        raise Exception("Configuração financeira não encontrada")

    Invoice.objects.create(
        aluno=aluno,
        tipo='MATRICULA',
        referencia=ano_letivo,
        valor=config.valor_matricula
    )
