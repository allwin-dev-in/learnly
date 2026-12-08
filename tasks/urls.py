from django.urls import path

from tasks.views import TaskCreateView
from tasks.views import TaskListView
from tasks.views import TaskRetriveUpdateView

urlpatterns=[
    path("add/",TaskCreateView.as_view()),
    path("list/",TaskListView.as_view()),
    path("<int:pk>/",TaskRetriveUpdateView.as_view()),

]