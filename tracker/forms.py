from django import forms
from .models import Application


class DateInput(forms.DateInput):
    input_type = "date"


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = [
            "company", "role", "apply_method", "link", "contact_email",
            "closing_date", "status", "applied_date", "follow_up_date", "notes",
        ]
        labels = {
            "apply_method": "How are you applying?",
            "link": "Link (if applying online)",
            "contact_email": "Email to apply to (if applying by email)",
        }
        widgets = {
            "closing_date": DateInput(format="%Y-%m-%d"),
            "applied_date": DateInput(format="%Y-%m-%d"),
            "follow_up_date": DateInput(format="%Y-%m-%d"),
            "notes": forms.Textarea(attrs={"rows": 3}),
        }

    def clean(self):
        cleaned = super().clean()
        if cleaned.get("apply_method") == "email" and not cleaned.get("contact_email"):
            self.add_error("contact_email", "Enter the email address you are applying to.")
        return cleaned