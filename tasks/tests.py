import pytest
from django.urls import reverse
from rest_framework import status
from .models import Task
import uuid


@pytest.mark.django_db
class TestTaskAPI:

    def test_get_task_list_empty(self, client):
        """Тест получения пустого списка задач"""
        url = reverse('tasks:task_list_create')
        response = client.get(url)

        assert response.status_code == status.HTTP_200_OK
        assert len(response.data) == 0

    def test_get_task_list_with_tasks(self, client):
        """Тест получения списка задач с данными"""
        task1 = Task.objects.create(title='Задача 1', status='CREATED')
        task2 = Task.objects.create(title='Задача 2', status='IN_PROGRESS')

        url = reverse('tasks:task_list_create')
        response = client.get(url)

        assert response.status_code == status.HTTP_200_OK
        assert len(response.data) == 2

        response_titles = [task['title'] for task in response.data]

        assert 'Задача 1' in response_titles
        assert 'Задача 2' in response_titles
        assert set(response_titles) == {'Задача 1', 'Задача 2'}

    def test_create_task_valid_data(self, client):
        """Тест создания задачи с валидными данными"""
        url = reverse('tasks:task_list_create')
        data = {
            'title': 'Тестовая задача',
            'description': 'Тестовое описание',
            'status': 'CREATED'
        }

        response = client.post(url, data, content_type='application/json')

        assert response.status_code == status.HTTP_201_CREATED
        assert response.data['title'] == 'Тестовая задача'
        assert response.data['description'] == 'Тестовое описание'
        assert response.data['status'] == 'CREATED'
        assert 'uuid' in response.data
        assert 'created_at' in response.data
        assert 'updated_at' in response.data

        assert Task.objects.count() == 1
        task = Task.objects.first()
        assert task.title == 'Тестовая задача'

    def test_create_task_with_default_status(self, client):
        """Тест создания задачи без указания статуса (должен использоваться по умолчанию)"""
        url = reverse('tasks:task_list_create')
        data = {
            'title': 'Тестовая задача'
        }

        response = client.post(url, data, content_type='application/json')

        assert response.status_code == status.HTTP_201_CREATED
        assert response.data['status'] == 'CREATED'

    def test_create_task_invalid_status(self, client):
        """Тест создания задачи с невалидным статусом"""
        url = reverse('tasks:task_list_create')
        data = {
            'title': 'Тестовая задача',
            'status': 'НЕВАЛИДНЫЙ_СТАТУС'
        }

        response = client.post(url, data, content_type='application/json')

        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert 'status' in response.data

    def test_create_task_missing_title(self, client):
        """Тест создания задачи без обязательного названия"""
        url = reverse('tasks:task_list_create')
        data = {
            'description': 'Тестовое описание'
        }

        response = client.post(url, data, content_type='application/json')

        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert 'title' in response.data

    def test_get_task_detail(self, client):
        """Тест получения деталей задачи"""
        task = Task.objects.create(title='Тестовая задача', status='CREATED')

        url = reverse('tasks:task_detail', kwargs={'uuid': task.uuid})
        response = client.get(url)

        assert response.status_code == status.HTTP_200_OK
        assert response.data['title'] == 'Тестовая задача'
        assert response.data['uuid'] == str(task.uuid)
        assert response.data['status'] == 'CREATED'

    def test_get_nonexistent_task(self, client):
        """Тест получения несуществующей задачи"""
        nonexistent_uuid = uuid.uuid4()
        url = reverse('tasks:task_detail', kwargs={'uuid': nonexistent_uuid})
        response = client.get(url)

        assert response.status_code == status.HTTP_404_NOT_FOUND

    def test_update_task_full(self, client):
        """Тест полного обновления задачи (PUT)"""
        task = Task.objects.create(title='Старое название', description='Старое описание', status='CREATED')

        url = reverse('tasks:task_detail', kwargs={'uuid': task.uuid})
        data = {
            'title': 'Новое название',
            'description': 'Новое описание',
            'status': 'IN_PROGRESS'
        }

        response = client.put(url, data, content_type='application/json')

        assert response.status_code == status.HTTP_200_OK
        assert response.data['title'] == 'Новое название'
        assert response.data['description'] == 'Новое описание'
        assert response.data['status'] == 'IN_PROGRESS'

        task.refresh_from_db()
        assert task.title == 'Новое название'
        assert task.status == 'IN_PROGRESS'

    def test_update_task_partial(self, client):
        """Тест частичного обновления задачи (PATCH)"""
        task = Task.objects.create(title='Старое название', description='Старое описание', status='CREATED')

        url = reverse('tasks:task_detail', kwargs={'uuid': task.uuid})
        data = {
            'title': 'Новое название'
        }

        response = client.patch(url, data, content_type='application/json')

        assert response.status_code == status.HTTP_200_OK
        assert response.data['title'] == 'Новое название'
        assert response.data['description'] == 'Старое описание'
        assert response.data['status'] == 'CREATED'

        task.refresh_from_db()
        assert task.title == 'Новое название'
        assert task.description == 'Старое описание'

    def test_update_task_invalid_status(self, client):
        """Тест обновления задачи с невалидным статусом"""
        task = Task.objects.create(title='Тестовая задача', status='CREATED')

        url = reverse('tasks:task_detail', kwargs={'uuid': task.uuid})
        data = {
            'status': 'НЕВАЛИДНЫЙ_СТАТУС'
        }

        response = client.patch(url, data, content_type='application/json')

        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert 'status' in response.data

    def test_delete_task(self, client):
        """Тест удаления задачи"""
        task = Task.objects.create(title='Тестовая задача', status='CREATED')

        url = reverse('tasks:task_detail', kwargs={'uuid': task.uuid})
        response = client.delete(url)

        assert response.status_code == status.HTTP_204_NO_CONTENT
        assert not Task.objects.filter(uuid=task.uuid).exists()

    def test_delete_nonexistent_task(self, client):
        """Тест удаления несуществующей задачи"""
        nonexistent_uuid = uuid.uuid4()
        url = reverse('tasks:task_detail', kwargs={'uuid': nonexistent_uuid})
        response = client.delete(url)

        assert response.status_code == status.HTTP_404_NOT_FOUND

    def test_all_status_values_work(self, client):
        """Тест, где все значения статусов работают корректно для создания и обновления"""
        status_values = ['CREATED', 'IN_PROGRESS', 'COMPLETED']

        for status_value in status_values:
            create_data = {
                'title': f'Задача со статусом {status_value}',
                'status': status_value
            }
            create_response = client.post(
                reverse('tasks:task_list_create'),
                create_data,
                content_type='application/json'
            )
            assert create_response.status_code == status.HTTP_201_CREATED
            assert create_response.data['status'] == status_value

            task_uuid = create_response.data['uuid']
            update_data = {'status': status_value}
            update_response = client.patch(
                reverse('tasks:task_detail', kwargs={'uuid': task_uuid}),
                update_data,
                content_type='application/json'
            )
            assert update_response.status_code == status.HTTP_200_OK
