from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import HostelAllocation, HostelRoom
from .forms import HostelAllocationForm

# Student View
@login_required
def student_hostel_view(request):
    allocation = HostelAllocation.objects.filter(student=request.user).first()
    return render(request, "hostel/student_hostel.html", {"allocation": allocation})

# Admin/Staff View
@login_required
def allocate_hostel(request):
    if request.user.role not in ["staff", "admin"]:
        return redirect("home")

    if request.method == "POST":
        form = HostelAllocationForm(request.POST)
        if form.is_valid():
            try:
                form.save()
                return redirect("allocate_hostel")
            except ValueError as e:
                form.add_error(None, str(e))
    else:
        form = HostelAllocationForm()

    allocations = HostelAllocation.objects.all()
    return render(request, "hostel/allocate_hostel.html", {"form": form, "allocations": allocations})
