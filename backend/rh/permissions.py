def is_admin(user):
    return user.is_authenticated and user.perfil == 'ADMIN'


def is_rh(user):
    return user.is_authenticated and user.perfil in ['ADMIN', 'RH']


def is_diretor(user):
    return user.is_authenticated and user.perfil == 'DIRECTOR_PEDAGOGICO'
