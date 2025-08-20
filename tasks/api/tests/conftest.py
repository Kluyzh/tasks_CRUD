import pytest
from rest_framework.test import APIClient

from api.models import Task

from .constants import PAGE_SIZE


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def task_object():
    return Task.objects.create(
        title='Test Task',
        description='Test Description'
    )


@pytest.fixture
def bunch_of_tasks():
    return Task.objects.bulk_create(
        Task(
            title=f'Test Task number {index}',
            description=f'Test Description number {index}'
        ) for index in range(PAGE_SIZE + 1)
    )


@pytest.fixture
def task_data():
    return {
        'title': 'Test Task',
        'description': 'Test Description',
        'status': Task.Status.CREATED
    }


@pytest.fixture
def task_invalid_data():
    return {
        'title': '',
        'status': 'invalid_status'
    }


@pytest.fixture
def create_task():
    def _create_task(**kwargs):
        return Task.objects.create(**kwargs)
    return _create_task
