
from django.urls import path
from . import views

urlpatterns = [
    path("", views.incident_list, name="incident_list"),
    path("create/", views.incident_create, name="incident_create"),
    path("<int:pk>/", views.incident_detail, name="incident_detail"),
    path("<int:pk>/edit/", views.incident_update, name="incident_update"),
    path("<int:pk>/close/", views.incident_close, name="incident_close"),
]
