from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),          # homepage
    path("<str:word>/", views.meaning, name="meaning"),  # API endpoint
]

