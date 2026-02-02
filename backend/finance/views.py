from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from finance.models import Invoice
from django.contrib.auth.decorators import login_required
from django.utils import timezone

@login_required
def lista_invoices(request):
    user = request.user
    # Aluno só vê suas invoices
    if hasattr(user, 'student_profile'):
        invoices = Invoice.objects.filter(aluno=user.student_profile)
    # Secretário e professor vêem invoices sem acesso ao módulo de auditoria
    elif user.groups.filter(name__in=['Secretario', 'Professor']).exists():
        invoices = Invoice.objects.all()
    # Admin e Diretor Pedagógico vêem tudo
    else:
        invoices = Invoice.objects.all()
    return render(request, 'finance/lista_invoices.html', {'invoices': invoices})

@login_required
def pagar_invoice(request, invoice_id):
    invoice = get_object_or_404(Invoice, id=invoice_id)

    if invoice.status != 'PENDENTE':
        messages.error(request, "Invoice já foi paga ou extornada.")
        return redirect('finance:lista_invoices')

    if request.method == 'POST':
        # Pagamento efetuado (simulação)
        invoice.status = 'PAGO'
        invoice.save()
        messages.success(request, f"Pagamento de {invoice.valor} efetuado com sucesso!")
        return redirect('finance:lista_invoices')

    return render(request, 'finance/pagar_invoice.html', {'invoice': invoice})

@login_required
def extornar_invoice(request, invoice_id):
    invoice = get_object_or_404(Invoice, id=invoice_id)

    if request.method == 'POST':
        justificativa = request.POST.get('justificativa')
        if not justificativa:
            messages.error(request, "Justificativa obrigatória para extorno!")
            return redirect('finance:extornar_invoice', invoice_id=invoice.id)
        invoice.status = 'EXTORNADO'
        invoice.justificativa_extorno = justificativa
        invoice.save()
        messages.success(request, f"Invoice extornada com sucesso!")
        return redirect('finance:lista_invoices')

    return render(request, 'finance/extornar_invoice.html', {'invoice': invoice})
