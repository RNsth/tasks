from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from .models import Task
from .serializers import TaskReadSerializer, TaskWriteSerializer
class TaskCreateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, user_id):
        if request.user.id != user_id:
            return Response({"error": "Unauthorized"},status=status.HTTP_403_FORBIDDEN)
        serializer = TaskWriteSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(created_by=request.user)
            return Response(TaskReadSerializer(serializer.instance).data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
class TaskListAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, user_id):
        if request.user.id != user_id:
            return Response({"error": "Unauthorized"},status=status.HTTP_403_FORBIDDEN)
        tasks = Task.objects.filter(created_by=request.user).order_by('-created_at')
        serializer = TaskReadSerializer(tasks, many=True)
        return Response(serializer.data)
class TaskDetailAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, user_id, pk):
        if request.user.id != user_id:
            return Response({"error": "Unauthorized"},status=status.HTTP_403_FORBIDDEN)
        try:
            task = Task.objects.get(pk=pk, created_by=request.user)
        except Task.DoesNotExist:
            return Response({"error": "Task not found"},status=status.HTTP_404_NOT_FOUND)
        serializer = TaskReadSerializer(task)
        return Response(serializer.data)
class TaskUpdateAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def patch(self, request, user_id, pk):
        if request.user.id != user_id:
            return Response({"error": "Unauthorized"},status=status.HTTP_403_FORBIDDEN)
        try:
            task = Task.objects.get(pk=pk, created_by=request.user)
        except Task.DoesNotExist:
            return Response({"error": "Task not found"},status=status.HTTP_404_NOT_FOUND)
        serializer = TaskWriteSerializer(task,data=request.data,partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(TaskReadSerializer(task).data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
class TaskDeleteAPIView(APIView):
    permission_classes = [IsAuthenticated]

    def delete(self, request, user_id, pk):
        if request.user.id != user_id:
            return Response({"error": "Unauthorized"},status=status.HTTP_403_FORBIDDEN)
        try:
            task = Task.objects.get(pk=pk, created_by=request.user)
        except Task.DoesNotExist:
            return Response({"error": "Task not found"},status=status.HTTP_404_NOT_FOUND)
        task.delete()
        return Response({"message": "Task deleted successfully"},status=status.HTTP_200_OK)