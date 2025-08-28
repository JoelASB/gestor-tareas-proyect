from django.test import TestCase
from django.core.exceptions import ValidationError
from .models import Task

class TaskModelTest(TestCase):
    
    def test_create_task_with_valid_title(self):
        """Test: Puedo crear una tarea con título válido"""
        task = Task.objects.create(title="Estudiar Django")
        self.assertEqual(task.title, "Estudiar Django")
        self.assertFalse(task.completed)
    
    def test_cannot_create_task_with_empty_title(self):
        """Test: No puedo crear tarea con título vacío"""
        with self.assertRaises(ValidationError):
            task = Task(title="")
            task.full_clean()
    
    def test_task_string_representation(self):
        """Test: String representation de la tarea"""
        task = Task.objects.create(title="Hacer compras")
        self.assertEqual(str(task), "Hacer compras")
    
    def test_task_default_completed_false(self):
        """Test: Por defecto las tareas no están completadas"""
        task = Task.objects.create(title="Leer libro")
        self.assertFalse(task.completed)