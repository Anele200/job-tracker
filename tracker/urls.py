from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("add/", views.add_application, name="add_application"),
    path("signup/", views.signup, name="signup"),
    path("application/<int:pk>/", views.application_detail, name="application_detail"),
    path("application/<int:pk>/edit/", views.edit_application, name="edit_application"),
    path("application/<int:pk>/status/", views.set_status, name="set_status"),
    path("item/<int:pk>/toggle/", views.toggle_item, name="toggle_item"),
    path("calendar/", views.calendar_file, name="calendar_file"),
]