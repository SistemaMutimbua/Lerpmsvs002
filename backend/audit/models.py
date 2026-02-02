from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.utils import timezone
from .models import Student
from classes.models import Class
from finance.utils import gerar_invoice_documento
from users.models import User
import uuid
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from io import BytesIO
from django.http import FileResponse

# -----------------------------
# Lista de alunos
# -----------------------------
def lista_alunos(request):
    alunos = Student.objects.all()
    return render(request, "students/lista_alunos.html", {"alunos": alunos})

# -----------------------------
# Novo aluno
# -----------------------------
def novo_aluno(request):
    turmas = Class.objects.filter(status='aberta')
    if request.method == "POST":
        nome = request.POST.get("nome")
        sobrenome = request.POST.get("sobrenome")
        codigo = str(uuid.uuid4())[:6].upper()
        turma_id = request.POST.get("classe_pretendida")
        turma = Class.objects.get(id=turma_id)

        aluno = Student.objects.create(
            codigo=codigo,
            nome=nome,
            sobrenome=sobrenome,
            classe_pretendida=turma.nome,
            turno=turma.turno
        )

        # Gera primeira mensalidade automaticamente
        gerar_invoice_documento(aluno, "MATRICULA", request.user)

        messages.success(request, "Aluno cadastrado com sucesso!")
        return redirect("students:lista_alunos")

    return render(request, "students/novo_aluno.html", {"turmas": turmas})

# -----------------------------
# Ficha PDF
# -----------------------------
def ficha_aluno_pdf(request, aluno_id):
    aluno = get_object_or_404(Student, id=aluno_id)
    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4)
    largura, altura = A4

    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawCentredString(largura/2, altura-40, "FICHA DO ALUNO")
    pdf.showPage()
    pdf.save()
    buffer.seek(0)
    return FileResponse(buffer, as_attachment=True, filename=f"ficha_{aluno.codigo}.pdf")


class AuditoriaRH(models.Model):
    usuario = models.ForeignKey('users.User', on_delete=models.PROTECT)
    acao = models.CharField(max_length=100)
    alvo = models.CharField(max_length=150)
    detalhes = models.JSONField()
    data = models.DateTimeField(auto_now_add=True)
    ip = models.GenericIPAddressField()
