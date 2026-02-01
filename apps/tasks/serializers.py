from .models import Task
from rest_framework import serializers
class TaskWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model=Task
        fields=['title','description','due_date']
    
    def validate_empty_values(self, data):
        return super().validate_empty_values(data)
    
class TaskReadSerializer(serializers.ModelSerializer):
    class Meta:
        model=Task
        fields='__all__'