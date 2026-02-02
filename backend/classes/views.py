from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Class, Subject, Schedule
from .forms import ClassForm, SubjectForm, ScheduleForm
from django.core.exceptions import ValidationError

# ── TURMAS ──
def class_list(request):
    classes = Class.objects.all()
    return render(request, 'classes/class_list.html', {'classes': classes})

def class_create(request):
    if request.method == 'POST':
        form = ClassForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Turma criada com sucesso!")
            return redirect('classes:class_list')
    else:
        form = ClassForm()
    return render(request, 'classes/class_form.html', {'form': form})

# ── DISCIPLINAS ──
def subject_list(request):
    subjects = Subject.objects.all()
    return render(request, 'classes/subject_list.html', {'subjects': subjects})

def subject_create(request):
    if request.method == 'POST':
        form = SubjectForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Disciplina criada com sucesso!")
            return redirect('classes:subject_list')
    else:
        form = SubjectForm()
    return render(request, 'classes/subject_form.html', {'form': form})

# ── HORÁRIOS ──
def schedule_list(request):
    schedules = Schedule.objects.select_related('classe', 'subject', 'professor').all()
    return render(request, 'classes/schedule_list.html', {'schedules': schedules})

def schedule_create(request):
    if request.method == 'POST':
        form = ScheduleForm(request.POST)
        if form.is_valid():
            try:
                schedule = form.save(commit=False)
                schedule.clean()  # valida descanso de 5 minutos e conflitos
                schedule.save()
                messages.success(request, "Horário criado com sucesso!")
                return redirect('classes:schedule_list')
            except ValidationError as e:
                messages.error(request, e.message)
    else:
        form = ScheduleForm()
    return render(request, 'classes/schedule_form.html', {'form': form})
