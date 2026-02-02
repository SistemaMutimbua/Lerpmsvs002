def validar_licenca(request):
    licenca = request.licenca
    if not licenca.ativa or licenca.valida_ate < timezone.now():
        raise PermissionDenied("Licença expirada")
