from django.urls import path

from health import views

urlpatterns = [
    path("", views.root),
    path("health", views.health),
    path("db", views.db_status),
]
