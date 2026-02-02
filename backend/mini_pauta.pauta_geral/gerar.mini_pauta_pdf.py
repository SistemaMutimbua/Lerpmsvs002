from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from io import BytesIO
from django.http import HttpResponse
from .models import MiniPauta, PautaGeral
from datetime import datetime

def gerar_pdf_mini_pauta(aluno_id, ano_lectivo):
    mini_pautas = MiniPauta.objects.filter(aluno_id=aluno_id, ano_lectivo=ano_lectivo)

    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4)
    largura, altura = A4

    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawCentredString(largura / 2, altura - 40, "MINI PAUTA")
    pdf.line(40, altura - 50, largura - 40, altura - 50)

    y = altura - 80
    pdf.setFont("Helvetica", 12)
    for mp in mini_pautas:
        pdf.drawString(50, y, f"{mp.disciplina}: {mp.nota}")
        y -= 20

    # Rodapé
    pdf.setFont("Helvetica-Oblique", 10)
    pdf.drawString(50, 30, f"LERP MS vs0002/1 | Gerado em {datetime.now().strftime('%d/%m/%Y %H:%M')}")

    pdf.showPage()
    pdf.save()
    buffer.seek(0)

    return HttpResponse(buffer, content_type='application/pdf')
