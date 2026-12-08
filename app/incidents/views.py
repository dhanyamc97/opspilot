

# Create your views here.

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.views.decorators.http import require_POST

from .models import Incident
from .forms import IncidentForm


def incident_list(request):
    incidents = Incident.objects.all()

    context = {
        "incidents": incidents,
        "total": incidents.count(),
        "open_count": incidents.filter(status="OPEN").count(),
        "investigating_count": incidents.filter(
            status="INVESTIGATING"
        ).count(),
        "resolved_count": incidents.filter(
            status="RESOLVED"
        ).count(),
    }

    return render(request, "incidents/incident_list.html", context)


def incident_detail(request, pk):
    incident = get_object_or_404(Incident, pk=pk)

    return render(
        request,
        "incidents/incident_detail.html",
        {"incident": incident}
    )


def incident_create(request):
    if request.method == "POST":
        form = IncidentForm(request.POST)

        if form.is_valid():
            incident = form.save()
            messages.success(request, "Incident created successfully.")
            return redirect("incident_detail", pk=incident.pk)
    else:
        form = IncidentForm()

    return render(
        request,
        "incidents/incident_form.html",
        {"form": form, "page_title": "Create Incident"}
    )


def incident_update(request, pk):
    incident = get_object_or_404(Incident, pk=pk)

    if request.method == "POST":
        form = IncidentForm(request.POST, instance=incident)

        if form.is_valid():
            form.save()
            messages.success(request, "Incident updated successfully.")
            return redirect("incident_detail", pk=incident.pk)
    else:
        form = IncidentForm(instance=incident)

    return render(
        request,
        "incidents/incident_form.html",
        {"form": form, "page_title": "Update Incident"}
    )


@require_POST
def incident_close(request, pk):
    incident = get_object_or_404(Incident, pk=pk)

    incident.status = Incident.Status.CLOSED
    incident.save(update_fields=["status", "updated_at"])

    messages.success(request, "Incident closed successfully.")

    return redirect("incident_detail", pk=incident.pk)
