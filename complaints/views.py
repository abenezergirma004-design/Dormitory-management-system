from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import ComplaintForm
from .models import Complaint


@login_required(login_url="login")
def complaint_list(request):
    if request.method == "POST":
        form = ComplaintForm(request.POST)
        if form.is_valid():
            complaint = form.save(commit=False)
            complaint.submitted_by = request.user
            complaint.save()
            return redirect("complaints:list")
    else:
        form = ComplaintForm()

    complaints = Complaint.objects.filter(submitted_by=request.user)
    return render(
        request,
        "complaints/complaint_list.html",
        {"form": form, "complaints": complaints},
    )


def get_own_pending(request, pk):
    return get_object_or_404(
        Complaint,
        pk=pk,
        submitted_by=request.user,
        status=Complaint.Status.PENDING,
    )


@login_required(login_url="login")
def complaint_edit(request, pk):
    complaint = get_own_pending(request, pk)
    form = ComplaintForm(request.POST or None, instance=complaint)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("complaints:list")
    return render(request, "complaints/complaint_edit.html", {"form": form})


@login_required(login_url="login")
@require_POST
def complaint_delete(request, pk):
    get_own_pending(request, pk).delete()
    return redirect("complaints:list")
