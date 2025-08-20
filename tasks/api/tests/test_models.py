from datetime import datetime

import pytest

from api.models import Task

pytestmark = pytest.mark.django_db


class TestTaskModel:
    def test_create_task(self, task_data):
        """Тест создания задачи."""
        task = Task.objects.create(**task_data)

        assert task.title == task_data['title']
        assert task.description == task_data['description']
        assert task.status == task_data['status']
        assert task.uuid is not None
        assert isinstance(task.created_at, datetime)
        assert isinstance(task.updated_at, datetime)

    def test_task_default_status(self, task_object):
        """Тест значения статуса по умолчанию"""
        assert task_object.status == Task.Status.CREATED

    def test_task_auto_now_add(self, task_object):
        """Тест автоматического добавления времени создания"""
        assert task_object.created_at is not None
        assert isinstance(task_object.created_at, datetime)
