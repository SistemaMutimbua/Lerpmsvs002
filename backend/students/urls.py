from django.urls import path
from . import views

app_name = 'students'

urlpatterns = [
    path('', views.student_list, name='student_list'),
    path('new/', views.student_create, name='student_create'),
    path('edit/<uuid:pk>/', views.student_edit, name='student_edit'),
    path('delete/<uuid:pk>/', views.student_delete, name='student_delete'),
]
