from django.urls import path

from courses.views import CourseCreateListView
from courses.views import CourseRetriveUpdateView


urlpatterns=[
    path("course/",CourseCreateListView.as_view()),
    path("course/<int:pk>/",CourseRetriveUpdateView.as_view()),

]