from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import FeeTransaction

@login_required
def student_fee_dashboard(request):
    student = request.user
    transactions = FeeTransaction.objects.filter(student=student)

    if request.method == "POST":
        # Simple form handling without Django forms
        amount = request.POST.get("amount")
        if amount:
            fee = FeeTransaction.objects.create(
                student=student,
                amount=amount,
                status="paid"  # For demo purposes, we mark it paid directly
            )
            fee.generate_receipt()
            return redirect("student_fee_dashboard")

    context = {
        "transactions": transactions,
    }
    return render(request, "fees/student_fee_dashboard.html", context)
