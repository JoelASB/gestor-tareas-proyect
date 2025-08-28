from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.exceptions import ValidationError
from .models import Task

def task_list(request):
    """Vista para mostrar todas las tareas"""
    tasks = Task.objects.all()
    return render(request, 'tareas/task_list.html', {'tasks': tasks})

def add_task(request):
    """Vista para agregar nueva tarea"""
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        
        if title:  # Validación básica
            try:
                task = Task.objects.create(title=title)
                messages.success(request, f'Tarea "{title}" agregada exitosamente')
                return redirect('task_list')
            except ValidationError as e:
                messages.error(request, str(e))
        else:
            messages.error(request, 'El título no puede estar vacío')
    
    return redirect('task_list')

def toggle_task(request, task_id):
    """Vista para marcar/desmarcar tarea como completada"""
    if request.method == 'POST':
        task = get_object_or_404(Task, id=task_id)
        task.completed = not task.completed
        task.save()
        
        status = "completada" if task.completed else "pendiente"
        messages.success(request, f'Tarea "{task.title}" marcada como {status}')
    
    return redirect('task_list')

def delete_task(request, task_id):
    """Vista para eliminar tarea"""
    if request.method == 'POST':
        task = get_object_or_404(Task, id=task_id)
        title = task.title
        task.delete()
        messages.success(request, f'Tarea "{title}" eliminada exitosamente')
    
    return redirect('task_list')