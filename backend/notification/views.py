from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from notifications.models import Notification
from notifications.forms import NotificationForm

@login_required
def lista_notificacoes(request):
    user = request.user
    perfil = None
    if hasattr(user, 'student_profile'):
        perfil = 'ALUNO'
    elif user.groups.filter(name='Professor').exists():
        perfil = 'PROFESSOR'
    elif user.groups.filter(name='Secretario').exists():
        perfil = 'SECRETARIO'
    elif user.groups.filter(name='Diretor').exists():
        perfil = 'DIRETOR'

    notificacoes = Notification.objects.filter(
        publico__in=[perfil, 'TODOS']
    ).order_by('-criado_em')
    return render(request, 'notifications/lista_notificacoes.html', {'notificacoes': notificacoes})


@login_required
def nova_notificacao(request):
    if not request.user.is_superuser and not request.user.groups.filter(name='Diretor').exists():
        return redirect('notifications:lista_notificacoes')

    if request.method == 'POST':
        form = NotificationForm(request.POST)
        if form.is_valid():
            notif = form.save(commit=False)
            notif.criado_por = request.user
            notif.marcar_enviada()
            return redirect('notifications:lista_notificacoes')
    else:
        form = NotificationForm()

    return render(request, 'notifications/nova_notificacao.html', {'form': form})
