from django.urls import path
from .views import (
    TaskCreateAPIView,
    TaskListAPIView,
    TaskDetailAPIView,
    TaskUpdateAPIView,
    TaskDeleteAPIView,
)

urlpatterns = [
    path('<int:user_id>/tasks/', TaskCreateAPIView.as_view(), name='task-create'),
    path('<int:user_id>/tasks/list/', TaskListAPIView.as_view(), name='task-list'),
    path('<int:user_id>/tasks/<int:pk>/', TaskDetailAPIView.as_view(), name='task-detail'),
    path('<int:user_id>/tasks/<int:pk>/update/', TaskUpdateAPIView.as_view(), name='task-update'),
    path('<int:user_id>/tasks/<int:pk>/delete/', TaskDeleteAPIView.as_view(), name='task-delete'),
]
