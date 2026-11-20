from django.urls import path

from rest_framework.authtoken.views import ObtainAuthToken

from accounts.views import SignupView
from accounts.views import UserRetriveUpdateDeleteView
from accounts.views import TrainerProfileRetriveUpdateView



urlpatterns=[
    path("signup/",SignupView.as_view()),
    path("token/",ObtainAuthToken.as_view()),
    path("user/<int:pk>/",UserRetriveUpdateDeleteView.as_view()),
    path("trainer/profile/<int:pk>/",TrainerProfileRetriveUpdateView.as_view()),

]