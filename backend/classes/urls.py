from django.urls import path
from . import views

app_name = 'classes'

urlpatterns = [
    path('classes/', views.class_list, name='class_list'),
    path('classes/new/', views.class_create, name='class_create'),
    path('subjects/', views.subject_list, name='subject_list'),
    path('subjects/new/', views.subject_create, name='subject_create'),
    path('schedules/', views.schedule_list, name='schedule_list'),
    path('schedules/new/', views.schedule_create, name='schedule_create'),
]
