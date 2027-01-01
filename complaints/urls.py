from django.urls import path

from . import views

app_name = "complaints"

urlpatterns = [
    path("", views.complaint_list, name="list"),
    path("<int:pk>/edit/", views.complaint_edit, name="edit"),
    path("<int:pk>/delete/", views.complaint_delete, name="delete"),
]
