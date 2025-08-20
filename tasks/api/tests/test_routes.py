import pytest
from rest_framework import status

from api.models import Task

from .constants import PAGE_SIZE, TASKS_URL

pytestmark = pytest.mark.django_db


class TestTaskViewSet:
    @pytest.mark.usefixtures('bunch_of_tasks')
    def test_list_tasks(self, api_client):
        """Тест получения списка задач"""
        response = api_client.get(TASKS_URL)

        assert response.status_code == status.HTTP_200_OK

    def test_retrieve_task(self, api_client, task_object):
        """Тест получения одной задачи"""
        response = api_client.get(f'{TASKS_URL}{task_object.uuid}/')

        assert response.status_code == status.HTTP_200_OK
        assert response.data['title'] == task_object.title
        assert response.data['uuid'] == str(task_object.uuid)

    def test_retrieve_nonexistent_task(self, api_client):
        """Тест получения несуществующей задачи"""
        nonexistent_uuid = '12345678-1234-1234-1234-123456789012'
        response = api_client.get(f'{TASKS_URL}{nonexistent_uuid}/')

        assert response.status_code == status.HTTP_404_NOT_FOUND

    def test_create_task(self, api_client, task_data):
        """Тест создания задачи"""
        response = api_client.post(TASKS_URL, task_data)

        assert response.status_code == status.HTTP_201_CREATED
        assert Task.objects.count() == 1

        task = Task.objects.first()

        assert task.title == task_data['title']
        assert task.description == task_data['description']
        assert task.status == Task.Status.CREATED

    def test_create_task_invalid_data(self, api_client, task_invalid_data):
        """Тест создания задачи с невалидными данными"""
        response = api_client.post(TASKS_URL, task_invalid_data)

        assert response.status_code == status.HTTP_400_BAD_REQUEST
        assert Task.objects.count() == 0

    def test_update_task(self, api_client, task_object):
        """Тест обновления задачи"""
        data = {
            'title': 'Updated Title',
            'status': Task.Status.IN_PROGRESS
        }
        response = api_client.patch(f'{TASKS_URL}{task_object.uuid}/', data)

        assert response.status_code == status.HTTP_200_OK

        task_object.refresh_from_db()

        assert task_object.title == 'Updated Title'
        assert task_object.status == Task.Status.IN_PROGRESS

    def test_update_task_put(self, api_client, task_object):
        """Тест полного обновления задачи методом PUT"""
        data = {
            'title': 'Updated Title',
            'description': 'Updated Description',
            'status': Task.Status.IN_PROGRESS
        }
        response = api_client.put(f'{TASKS_URL}{task_object.uuid}/', data)

        assert response.status_code == status.HTTP_200_OK

        task_object.refresh_from_db()

        assert task_object.title == 'Updated Title'
        assert task_object.description == 'Updated Description'
        assert task_object.status == Task.Status.IN_PROGRESS

    def test_update_nonexistent_task(self, api_client):
        """Тест обновления несуществующей задачи"""
        nonexistent_uuid = '12345678-1234-1234-1234-123456789012'
        data = {'title': 'Updated Title'}
        response = api_client.patch(f'{TASKS_URL}{nonexistent_uuid}/', data)

        assert response.status_code == status.HTTP_404_NOT_FOUND

    def test_delete_task(self, api_client, task_object):
        """Тест удаления задачи"""
        response = api_client.delete(f'{TASKS_URL}{task_object.uuid}/')

        assert response.status_code == status.HTTP_204_NO_CONTENT
        assert Task.objects.count() == 0

    def test_delete_nonexistent_task(self, api_client):
        """Тест удаления несуществующей задачи"""
        nonexistent_uuid = '12345678-1234-1234-1234-123456789012'
        response = api_client.delete(f'{TASKS_URL}{nonexistent_uuid}/')

        assert response.status_code == status.HTTP_404_NOT_FOUND

    def test_task_filtering_by_status(self, api_client, create_task):
        """Тест фильтрации задач по статусу"""
        create_task(title='Task 1', status=Task.Status.CREATED)
        create_task(title='Task 2', status=Task.Status.IN_PROGRESS)
        create_task(title='Task 3', status=Task.Status.COMPLETED)
        response = api_client.get(f'{TASKS_URL}?status=created')

        assert response.status_code == status.HTTP_200_OK
        assert len(response.data['results']) == 1
        assert response.data['results'][0]['title'] == 'Task 1'

        response = api_client.get(f'{TASKS_URL}?status=in_progress')

        assert response.status_code == status.HTTP_200_OK
        assert len(response.data['results']) == 1
        assert response.data['results'][0]['title'] == 'Task 2'

    def test_task_search(self, api_client, create_task):
        """Тест поиска задач"""
        create_task(title='Important task', description='Very important')
        create_task(title='Regular task', description='Not important')
        response = api_client.get(f'{TASKS_URL}?search=Important')

        assert response.status_code == status.HTTP_200_OK
        assert len(response.data['results']) == 1
        assert response.data['results'][0]['title'] == 'Important task'

    @pytest.mark.usefixtures('bunch_of_tasks')
    def test_pagination(self, api_client):
        """Тест пагинации"""
        response = api_client.get(TASKS_URL)

        assert response.status_code == status.HTTP_200_OK
        assert 'count' in response.data
        assert 'next' in response.data
        assert 'previous' in response.data
        assert 'results' in response.data
        assert len(response.data['results']) == PAGE_SIZE
