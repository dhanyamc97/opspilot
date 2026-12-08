
from django import forms
from .models import Incident


class IncidentForm(forms.ModelForm):

    class Meta:
        model = Incident

        fields = [
            "title",
            "priority",
            "status",
            "description",
            "notes",
        ]

        widgets = {
            "description": forms.Textarea(attrs={"rows": 4}),
            "notes": forms.Textarea(attrs={"rows": 3}),
        }
