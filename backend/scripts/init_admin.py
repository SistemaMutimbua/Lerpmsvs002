import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "lerp.settings")
django.setup()

from users.models import User

if not User.objects.filter(username="admin").exists():
    User.objects.create_superuser(
        username="admin",
        email="admin@lerp.com",
        password="Admin123!",
        perfil="ADMIN",
        aprovado=True
    )
    print("✅ Admin padrão criado: admin / Admin123!")
else:
    print("Admin já existe")
