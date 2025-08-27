from tasks.apps import TasksConfig
from django.urls import path
from .views import TaskListCreateView, TaskRetrieveUpdateDestroyView


app_name = TasksConfig.name

urlpatterns = [
    path("tasks/", TaskListCreateView.as_view(), name="task_list_create"),
    path("tasks/<uuid:uuid>/", TaskRetrieveUpdateDestroyView.as_view(), name="task_detail"),
]
