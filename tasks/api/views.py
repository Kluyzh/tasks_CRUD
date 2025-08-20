from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import filters, viewsets

from .models import Task
from .serializers import TaskSerializer


class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    lookup_field = 'uuid'
    filter_backends = (DjangoFilterBackend, filters.SearchFilter)
    filterset_fields = ('status',)
    search_fields = ('title',)

    def get_queryset(self):
        return self.queryset.order_by('-created_at')
