from django.urls import path

from .views import create_lead, hello

urlpatterns = [
    path("hello/", hello),
    path("leads/", create_lead),
]
