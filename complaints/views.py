from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import ComplaintForm
from .models import Complaint


@login_required(login_url='login')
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
