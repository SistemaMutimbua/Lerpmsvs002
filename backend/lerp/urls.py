from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    # Módulos principais
    path('api/users/', include('apps.users.urls')),
    path('api/students/', include('apps.students.urls')),
    path('api/classes/', include('apps.classes.urls')),
    path('api/academic/', include('apps.academic.urls')),
    path('api/finance/', include('apps.finance.urls')),
    path('api/documents/', include('apps.documents.urls')),
    path('api/notifications/', include('apps.notifications.urls')),
    path('api/audit/', include('apps.audit.urls')),
    path('api/schedules/', include('apps.schedules.urls')),
    path('api/hr/', include('apps.hr.urls')),
    path('api/config/', include('apps.config.urls')),
]
