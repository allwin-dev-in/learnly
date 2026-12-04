from django.db import models

from accounts.models import User
from courses.models import Courses

# Create your models here.
class Enrollment(models.Model):
    student=models.ForeignKey(User,on_delete=models.CASCADE)
    course=models.ForeignKey(Courses,on_delete=models.CASCADE)
    STATUS_CHOICES=(
        ("course_started","Course Started"),
        ("course_ongoing","Course Ongoing"),
        ("course_completed","Course Complete")      
    )
    status=models.CharField(max_length=50,choices=STATUS_CHOICES,default="course_started")
    created_at=models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together=("course","student")

