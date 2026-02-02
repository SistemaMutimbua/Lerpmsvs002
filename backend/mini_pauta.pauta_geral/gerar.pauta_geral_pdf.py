from .models import PautaGeral, MiniPauta

def gerar_pdf_pauta_geral(request, turma_id, ano_lectivo):
    pautas = PautaGeral.objects.filter(turma_id=turma_id, ano_lectivo=ano_lectivo)
    if not pautas.exists():
        return HttpResponse("Nenhuma pauta geral encontrada.", status=404)

    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4)
    largura, altura = A4

    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawCentredString(largura/2, altura-40, "PAUTA GERAL")
    pdf.line(40, altura-50, largura-40, altura-50)

    y = altura - 80
    pdf.setFont("Helvetica", 12)

    for pauta in pautas:
        aluno_nome = f"{pauta.aluno.nome} {pauta.aluno.sobrenome}"
        pdf.drawString(50, y, f"Aluno: {aluno_nome}")
        y -= 20
        mini_pautas = MiniPauta.objects.filter(aluno=pauta.aluno, turma=pauta.turma, ano_lectivo=ano_lectivo)
        for mp in mini_pautas:
            status = "Fechada" if not mp.editavel else "Aberta"
            pdf.drawString(60, y, f"{mp.disciplina}: {mp.nota} | Status: {status}")
            y -= 18

        pdf.drawString(50, y, "-"*70)
        y -= 20

        # Quebra de página automática
        if y < 100:
            pdf.showPage()
            y = altura - 80

    # Rodapé
    pdf.setFont("Helvetica-Oblique", 10)
    pdf.drawString(50, 30, f"LERP MS vs0002/1 | Gerado em {datetime.now().strftime('%d/%m/%Y %H:%M')}")

    pdf.showPage()
    pdf.save()
    buffer.seek(0)

    return HttpResponse(buffer, content_type='application/pdf')
