from django.contrib import admin
from django.urls import path
from core import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("toggle/<int:task_id>/", views.toggle_done, name="toggle"),
    path("delete/<int:task_id>/", views.delete_task, name="delete"),
]

