from django.shortcuts import render
from admissions.models import Student
from fees.models import FeeTransaction
from hostel.models import HostelRoom, HostelAllocation
from django.db.models import Count, Sum
from django.contrib.auth.decorators import login_required

@login_required
def student_dashboard(request):
    student = request.user
    fees = student.feetransaction_set.all()
    total_paid = fees.filter(status="paid").aggregate(total=Sum('amount'))['total'] or 0
    total_pending = fees.filter(status="pending").aggregate(total=Sum('amount'))['total'] or 0

    hostel_allocation = getattr(student, 'student_hostel', None)
    
    context = {
        "total_paid": total_paid,
        "total_pending": total_pending,
        "hostel_allocation": hostel_allocation,
        "fees": fees,
    }
    return render(request, "dashboard/student_dashboard.html", context)

@login_required
def staff_dashboard(request):
    # Example: staff can view all students
    students = Student.objects.all()
    return render(request, "dashboard/staff_dashboard.html", {"students": students})

@login_required
def admin_dashboard(request):
    # Student stats
    total_students = Student.objects.count()
    students_per_course = Student.objects.values('course').annotate(count=Count('id'))

    # Fee stats
    total_fees = FeeTransaction.objects.filter(status="paid").aggregate(total=Sum("amount"))["total"] or 0
    fees_per_student = FeeTransaction.objects.values('student__username').annotate(total=Sum('amount'))

    # Hostel stats
    total_rooms = HostelRoom.objects.count()
    occupied_rooms = HostelRoom.objects.aggregate(occ=Sum('occupied'))['occ'] or 0
    room_occupancy = list(HostelRoom.objects.values('room_number', 'occupied'))

    context = {
        "total_students": total_students,
        "total_fees": total_fees,
        "total_rooms": total_rooms,
        "occupied_rooms": occupied_rooms,
        "students_per_course": list(students_per_course),
        "fees_per_student": list(fees_per_student),
        "room_occupancy": room_occupancy,
    }
    return render(request, "dashboard/admin_dashboard.html", context)
