@login_required
def relatorios_rh(request):
    if not is_admin(request.user):
        return redirect('sem_permissao')

    funcionarios = Funcionario.objects.select_related(
        'departamento', 'cargo'
    )

    return render(request, 'rh/relatorios.html', {
        'funcionarios': funcionarios
    })
