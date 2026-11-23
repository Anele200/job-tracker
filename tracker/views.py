from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render

from .forms import ApplicationForm
from .models import Application, ChecklistItem

DEFAULT_CHECKLIST = [
    "CV updated",
    "Cover letter addressed to the correct company",
    "Certified ID copy",
    "Academic results",
]


def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("dashboard")
    else:
        form = UserCreationForm()
    return render(request, "registration/signup.html", {"form": form})


@login_required
def dashboard(request):
    applications = Application.objects.filter(user=request.user)
    return render(request, "dashboard.html", {"applications": applications})


@login_required
def add_application(request):
    if request.method == "POST":
        form = ApplicationForm(request.POST)
        if form.is_valid():
            application = form.save(commit=False)
            application.user = request.user
            application.save()
            for name in DEFAULT_CHECKLIST:
                ChecklistItem.objects.create(application=application, name=name)
            return redirect("dashboard")
    else:
        form = ApplicationForm()
    return render(request, "application_form.html", {"form": form})