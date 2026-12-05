from django.urls import path

from enrollment.views import EnrollmentCreateVIew
from enrollment.views import EnrollmentUpdateView

urlpatterns=[
    path("add/<int:pk>/",EnrollmentCreateVIew.as_view()),
    path("update/<int:pk>/",EnrollmentUpdateView.as_view()),
]