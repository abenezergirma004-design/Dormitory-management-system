from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import MaintenanceRequestForm
from .models import MaintenanceRequest


@login_required(login_url="login")
def request_list(request):
    form = MaintenanceRequestForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        item = form.save(commit=False)
        item.requested_by = request.user
        item.save()
        return redirect("maintenance:list")

    items = MaintenanceRequest.objects.filter(requested_by=request.user)
    return render(
        request,
        "maintenance/request_list.html",
        {"form": form, "items": items},
    )
