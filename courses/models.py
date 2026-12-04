from django.db import models

from accounts.models import TrainerProfile
from accounts.models import User

# Create your models here.


class Courses(models.Model):
    title=models.CharField(max_length=200, null=False)
    description=models.TextField(blank=True)
    CATEGORY_CHOICES = (
    ("Web Development", "web-development"),
    ("Backend & APIs", "backend-and-apis"),
    ("Frontend & UI", "frontend-and-ui"),
    ("Mobile App Development", "mobile-app-development"),
    ("Data Science & Analytics", "data-science-and-analytics"),
    ("Machine Learning & AI", "machine-learning-and-ai"),
    ("Databases & SQL", "databases-and-sql"),
    ("Cloud & DevOps", "cloud-and-devops"),
    ("Cybersecurity", "cybersecurity"),
    ("Programming Fundamentals", "programming-fundamentals"),
    ("Software Architecture & Testing", "software-architecture-and-testing"),
    ("UI/UX & Product Design", "ui-ux-and-product-design"),
    ("Career & Interview Prep", "career-and-interview-prep")
    )
    category=models.CharField(max_length=200,choices=CATEGORY_CHOICES,null=False)
    trainer=models.ForeignKey(User,on_delete=models.CASCADE,related_name="course_trainer")

    DURATION_CHOICES=(
        ("3 Months","three-months"),
        ("6 Months","six-months")
    )
    duration=models.CharField(max_length=100,choices=DURATION_CHOICES,null=False)
    language=models.CharField(max_length=100,null=False)
    price=models.DecimalField(max_digits=8,decimal_places=2)
    created_by=models.ForeignKey(User,on_delete=models.CASCADE)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title



