from django.urls import path

from enrollment.views import EnrollmentCreateVIew

urlpatterns=[
    path("add/<int:pk>/",EnrollmentCreateVIew.as_view()),
    
]