from django.db import models

from modules.models import Modules

from accounts.models import User

# Create your models here.

class Lesson(models.Model):
    title=models.CharField(max_length=200,null=False)
    description=models.TextField(null=True)
    video_url=models.URLField(null=False)
    lesson_number=models.PositiveIntegerField(unique=True,null=False)
    module=models.ForeignKey(Modules,on_delete=models.CASCADE,null=False)
    duration=models.CharField(max_length=100,null=False)
    created_by=models.ForeignKey(User,on_delete=models.CASCADE,null=False)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

