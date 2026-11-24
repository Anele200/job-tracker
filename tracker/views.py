from datetime import timedelta

from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from .forms import ApplicationForm
from .models import Application, ChecklistItem

DEFAULT_CHECKLIST = [
    "CV updated",
    "Cover letter addressed to the correct company",
    "Certified ID copy",
    "Academic results",
]
EMAIL_EXTRA_ITEM = "Attachments added (CV and cover letter)"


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
    today = timezone.localdate()
    applications = Application.objects.filter(user=request.user)
    follow_ups = applications.filter(
        status=Application.Status.APPLIED, follow_up_date__lte=today
    )
    return render(
        request,
        "dashboard.html",
        {"applications": applications, "follow_ups": follow_ups},
    )


@login_required
def add_application(request):
    if request.method == "POST":
        form = ApplicationForm(request.POST)
        if form.is_valid():
            application = form.save(commit=False)
            application.user = request.user
            application.save()
            items = list(DEFAULT_CHECKLIST)
            if application.apply_method == Application.Method.EMAIL:
                items.append(EMAIL_EXTRA_ITEM)
            for name in items:
                ChecklistItem.objects.create(application=application, name=name)
            return redirect("dashboard")
    else:
        form = ApplicationForm()
    return render(request, "application_form.html", {"form": form})


@login_required
def application_detail(request, pk):
    application = get_object_or_404(Application, pk=pk, user=request.user)
    return render(
        request,
        "application_detail.html",
        {"app": application, "statuses": Application.Status.choices},
    )


@login_required
def edit_application(request, pk):
    application = get_object_or_404(Application, pk=pk, user=request.user)
    if request.method == "POST":
        form = ApplicationForm(request.POST, instance=application)
        if form.is_valid():
            form.save()
            return redirect("application_detail", pk=application.pk)
    else:
        form = ApplicationForm(instance=application)
    return render(request, "application_form.html", {"form": form, "editing": True})


@login_required
@require_POST
def toggle_item(request, pk):
    item = get_object_or_404(ChecklistItem, pk=pk, application__user=request.user)
    item.done = not item.done
    item.save()
    return redirect("application_detail", pk=item.application.pk)


@login_required
@require_POST
def set_status(request, pk):
    application = get_object_or_404(Application, pk=pk, user=request.user)
    new_status = request.POST.get("status")
    if new_status in Application.Status.values:
        application.status = new_status
        if new_status == Application.Status.APPLIED:
            if not application.applied_date:
                application.applied_date = timezone.localdate()
            if not application.follow_up_date:
                application.follow_up_date = timezone.localdate() + timedelta(days=14)
        application.save()
    return redirect("application_detail", pk=application.pk)


@login_required
def calendar_file(request):
    stamp = timezone.now().strftime("%Y%m%dT%H%M%SZ")
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Job Tracker//EN"]
    planned = Application.objects.filter(
        user=request.user, status=Application.Status.PLANNED
    )
    for app in planned:
        start = app.closing_date.strftime("%Y%m%d")
        end = (app.closing_date + timedelta(days=1)).strftime("%Y%m%d")
        title = f"Deadline: {app.role} at {app.company}".replace(",", " ")
        lines += [
            "BEGIN:VEVENT",
            f"UID:application-{app.pk}@jobtracker",
            f"DTSTAMP:{stamp}",
            f"DTSTART;VALUE=DATE:{start}",
            f"DTEND;VALUE=DATE:{end}",
            f"SUMMARY:{title}",
            "BEGIN:VALARM",
            "ACTION:DISPLAY",
            "DESCRIPTION:Application closes tomorrow",
            "TRIGGER:-PT15H",
            "END:VALARM",
            "END:VEVENT",
        ]
    lines.append("END:VCALENDAR")
    response = HttpResponse("\r\n".join(lines) + "\r\n", content_type="text/calendar")
    response["Content-Disposition"] = 'attachment; filename="deadlines.ics"'
    return response