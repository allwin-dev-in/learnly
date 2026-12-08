from django.db import models

from accounts.models import User

from modules.models import Modules

# Create your models here.

class Task(models.Model):
    title=models.CharField(max_length=100,null=False)
    description=models.TextField(null=True)
    files=models.FileField(null=True)
    module=models.ForeignKey(Modules,on_delete=models.CASCADE)
    created_by=models.ForeignKey(User,on_delete=models.CASCADE)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)