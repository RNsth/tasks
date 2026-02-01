from django.db import models
from apps.accounts.models import Usermodel
# Create your models here.
class Task(models.Model):
    title=models.CharField(max_length=30)
    created_at=models.DateTimeField(auto_now_add=True)
    description=models.TextField(blank=True)
    due_date=models.DateField()
    updated_at=models.DateTimeField(auto_now=True)
    created_by=models.ForeignKey(Usermodel,on_delete=models.CASCADE,related_name='created_tasks')
    def __str__(self):
        return self.title
    