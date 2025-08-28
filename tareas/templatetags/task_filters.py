from django import template

register = template.Library()

@register.filter
def filter_completed(tasks):
    """Filtro para obtener tareas completadas"""
    return [task for task in tasks if task.completed]

@register.filter
def filter_pending(tasks):
    """Filtro para obtener tareas pendientes"""
    return [task for task in tasks if not task.completed]

@register.filter
def count_completed(tasks):
    """Contar tareas completadas"""
    return len([task for task in tasks if task.completed])

@register.filter
def count_pending(tasks):
    """Contar tareas pendientes"""
    return len([task for task in tasks if not task.completed])