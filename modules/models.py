from django.db import models

from courses.models import Courses
from accounts.models import User

# Create your models here.
class Modules(models.Model):
    title=models.CharField(max_length=200,null=False)
    module_number=models.PositiveIntegerField(null=False)
    course=models.ForeignKey(Courses,on_delete=models.CASCADE)
    created_by=models.ForeignKey(User,on_delete=models.CASCADE)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title