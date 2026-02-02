from datetime import date
from students.models import Student
from finance.models import Invoice, FeeConfig

def gerar_mensalidades():
    hoje = date.today()

    if hoje.day != 5:
        return

    referencia = hoje.strftime('%Y-%m')

    for aluno in Student.objects.filter(ativo=True):
        existe = Invoice.objects.filter(
            aluno=aluno,
            tipo='MENSALIDADE',
            referencia=referencia
        ).exists()

        if existe:
            continue

        config = FeeConfig.objects.filter(
            classe=aluno.classe,
            regime=aluno.regime,
            ativo=True
        ).first()

        if not config:
            continue

        Invoice.objects.create(
            aluno=aluno,
            tipo='MENSALIDADE',
            referencia=referencia,
            valor=config.valor_mensalidade
        )
