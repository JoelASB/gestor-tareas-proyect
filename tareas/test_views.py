from django.test import TestCase, Client
from django.urls import reverse
from .models import Task

class TaskViewTest(TestCase):
    
    def setUp(self):
        self.client = Client()
        self.task = Task.objects.create(title="Tarea de prueba")
    
    def test_task_list_view(self):
        """Test: Puedo ver la lista de tareas"""
        response = self.client.get(reverse('task_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Tarea de prueba")
    
    def test_add_task_post(self):
        """Test: Puedo agregar una tarea via POST"""
        response = self.client.post(reverse('add_task'), {
            'title': 'Nueva tarea'
        })
        self.assertEqual(response.status_code, 302)  # Redirect después de crear
        self.assertTrue(Task.objects.filter(title='Nueva tarea').exists())
    
    def test_add_task_empty_title(self):
        """Test: No puedo agregar tarea con título vacío"""
        initial_count = Task.objects.count()
        response = self.client.post(reverse('add_task'), {
            'title': ''
        })
        self.assertEqual(Task.objects.count(), initial_count)
    
    def test_complete_task(self):
        """Test: Puedo marcar tarea como completada"""
        response = self.client.post(reverse('toggle_task', args=[self.task.id]))
        self.task.refresh_from_db()
        self.assertTrue(self.task.completed)
    
    def test_delete_task(self):
        """Test: Puedo eliminar una tarea"""
        task_id = self.task.id
        response = self.client.post(reverse('delete_task', args=[task_id]))
        self.assertEqual(response.status_code, 302)
        self.assertFalse(Task.objects.filter(id=task_id).exists())