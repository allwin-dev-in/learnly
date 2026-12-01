from django.urls import path

from courses.views import CourseCreateListView
from courses.views import CourseRetriveUpdateView
# from courses.views import ModuleCreatelist

urlpatterns=[
    path("course/add/",CourseCreateListView.as_view()),
    path("course/<int:pk>/",CourseRetriveUpdateView.as_view()),
    # path("module/add/",ModuleCreatelist.as_view()),
]