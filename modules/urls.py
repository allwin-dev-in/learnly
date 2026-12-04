from django.urls import path

from modules.views import ModuleCreateView
from modules.views import ModuleRetriveUpdateView


urlpatterns=[
    path("add/",ModuleCreateView.as_view()),
    path("<int:pk>/",ModuleRetriveUpdateView.as_view()),
]