from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("add/", views.add_application, name="add_application"),
    path("signup/", views.signup, name="signup"),
]