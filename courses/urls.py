from django.urls import path

from courses.views import CourseCreateListView
from courses.views import CourseRetriveUpdateView

urlpatterns=[
    path("add/",CourseCreateListView.as_view()),
    path("<int:pk>/",CourseRetriveUpdateView.as_view()),
]