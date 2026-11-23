from django.conf import settings
from django.db import models
from django.utils import timezone


class Application(models.Model):
    class Status(models.TextChoices):
        PLANNED = "planned", "Planned"
        APPLIED = "applied", "Applied"
        INTERVIEW = "interview", "Interview"
        OFFER = "offer", "Offer"
        REJECTED = "rejected", "Rejected"
        NO_RESPONSE = "no_response", "No response"

    class Method(models.TextChoices):
        PORTAL = "portal", "Online portal or website"
        EMAIL = "email", "Email"
        OTHER = "other", "Other (in person, post)"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="applications"
    )
    company = models.CharField(max_length=120)
    role = models.CharField(max_length=120)
    apply_method = models.CharField(
        max_length=10, choices=Method.choices, default=Method.PORTAL
    )
    link = models.URLField(blank=True)
    contact_email = models.EmailField(blank=True)
    closing_date = models.DateField()
    status = models.CharField(
        max_length=20, choices=Status.choices, default=Status.PLANNED
    )
    applied_date = models.DateField(null=True, blank=True)
    follow_up_date = models.DateField(null=True, blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["closing_date"]

    def __str__(self):
        return f"{self.role} at {self.company}"

    @property
    def days_left(self):
        return (self.closing_date - timezone.localdate()).days

    @property
    def is_overdue(self):
        return self.status == self.Status.PLANNED and self.days_left < 0


class ChecklistItem(models.Model):
    application = models.ForeignKey(
        Application, on_delete=models.CASCADE, related_name="checklist"
    )
    name = models.CharField(max_length=120)
    done = models.BooleanField(default=False)

    def __str__(self):
        return self.name