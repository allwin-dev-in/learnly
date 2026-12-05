from django.urls import path

from review.views import ReviewCreateView

urlpatterns=[

    path("add/",ReviewCreateView.as_view()),

]