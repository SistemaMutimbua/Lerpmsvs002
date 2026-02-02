from django import forms
from .models import Class, Subject, Schedule

class ClassForm(forms.ModelForm):
    class Meta:
        model = Class
        fields = '__all__'

class SubjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        fields = '__all__'

class ScheduleForm(forms.ModelForm):
    class Meta:
        model = Schedule
        fields = '__all__'
