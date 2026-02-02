from finance.models import FinancialService, Invoice
from django.utils import timezone

def gerar_invoice_documento(aluno, servico_nome, usuario_solicitante):
    """
    Gera uma invoice para um serviço financeiro (documento) para um aluno.
    """
    try:
        servico = FinancialService.objects.get(nome=servico_nome, ativo=True)
    except FinancialService.DoesNotExist:
        raise ValueError(f"Serviço '{servico_nome}' não encontrado ou inativo.")

    referencia = f"{servico_nome}-{timezone.now().year}-{aluno.id}"

    invoice = Invoice.objects.create(
        aluno=aluno,
        tipo='DOCUMENTO',
        referencia=referencia,
        valor=servico.valor,
        status='PENDENTE',
        criado_por=usuario_solicitante
    )

    return invoice
