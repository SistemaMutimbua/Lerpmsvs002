import os
from io import BytesIO
from django.core.files.base import ContentFile
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from datetime import datetime

from finance.models import FinancialService, Invoice
from django.utils import timezone


def gerar_pdf_documento(invoice):
    """
    Gera PDF único para um documento financeiro (boletim, certificado, declaração).
    Salva no campo 'arquivo' da invoice.
    """
    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4)
    largura, altura = A4

    # Cabeçalho
    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawCentredString(largura / 2, altura - 50, f"{invoice.tipo} - {invoice.aluno.nome} {invoice.aluno.sobrenome}")
    pdf.line(40, altura - 60, largura - 40, altura - 60)

    # Dados do aluno
    y = altura - 100
    pdf.setFont("Helvetica", 12)
    pdf.drawString(50, y, f"Código: {invoice.aluno.codigo}")
    y -= 20
    pdf.drawString(50, y, f"Classe: {invoice.aluno.classe_pretendida} - Turno: {invoice.aluno.turno}")
    y -= 20
    pdf.drawString(50, y, f"Ano Letivo: {invoice.aluno.ano_lectivo}")

    # Rodapé oficial
    pdf.setFont("Helvetica-Oblique", 10)
    pdf.drawString(50, 30, "LERP MS vs0002/1")
    pdf.drawString(400, 30, f"Emitido: {datetime.now().strftime('%d/%m/%Y %H:%M')}")

    pdf.showPage()
    pdf.save()
    buffer.seek(0)

    # Salvar no campo arquivo da invoice
    filename = f"{invoice.referencia}.pdf"
    invoice.arquivo.save(filename, ContentFile(buffer.read()))
    invoice.save()

def gerar_invoice_documento(aluno, servico_nome, usuario_solicitante):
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
