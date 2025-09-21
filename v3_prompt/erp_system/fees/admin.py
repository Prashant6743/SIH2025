from django.contrib import admin
from .models import FeeTransaction

@admin.register(FeeTransaction)
class FeeTransactionAdmin(admin.ModelAdmin):
    list_display = ("txn_id", "student", "amount", "status", "payment_date")
    search_fields = ("txn_id", "student__username")
    list_filter = ("status",)
    actions = ["mark_as_paid"]

    def mark_as_paid(self, request, queryset):
        for obj in queryset:
            obj.status = "paid"
            obj.generate_receipt()  # generate PDF receipt
        self.message_user(request, "Selected transactions marked as paid and receipts generated.")
    mark_as_paid.short_description = "Mark selected transactions as Paid & generate receipt"
