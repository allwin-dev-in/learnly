from django.urls import path

from modules.views import ModuleCreateView

urlpatterns=[
    path("add/",ModuleCreateView.as_view()),
]