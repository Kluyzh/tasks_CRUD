import uuid

from django.db import models


class Task(models.Model):
    class Status(models.TextChoices):
        CREATED = 'created', 'Создана'
        IN_PROGRESS = 'in_progress', 'В работе'
        COMPLETED = 'completed', 'Завершена'

    uuid = models.UUIDField(
        'UUID',
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )
    title = models.CharField('Название', max_length=256)
    description = models.TextField('Описание', blank=True)
    status = models.CharField(
        'Статус',
        max_length=11,
        choices=Status.choices,
        default=Status.CREATED,
    )
    created_at = models.DateTimeField('Создана', auto_now_add=True)
    updated_at = models.DateTimeField('Обновлена', auto_now=True)

    class Meta:
        verbose_name = 'Задача'
        verbose_name_plural = 'Задачи'
        ordering = ('-created_at',)

    def __str__(self):
        return self.title
