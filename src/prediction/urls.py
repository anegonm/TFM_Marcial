from django.urls import path
from .views import PredictAPIView, form_view

urlpatterns = [
    path("predict/", PredictAPIView.as_view()),
    path("form/", form_view),
]
