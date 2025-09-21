from django.db import models
from accounts.models import VGPUser
import uuid
from django.core.files.base import ContentFile
from io import BytesIO
from reportlab.pdfgen import canvas

class FeeTransaction(models.Model):
    STATUS_CHOICES = (
        ("pending", "Pending"),
        ("paid", "Paid"),
    )

    student = models.ForeignKey(VGPUser, on_delete=models.CASCADE, limit_choices_to={"role": "student"})
    txn_id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    payment_date = models.DateTimeField(auto_now_add=True)
    receipt_pdf = models.FileField(upload_to="receipts/", null=True, blank=True)

    def __str__(self):
        return f"{self.student.username} - {self.amount} ({self.status})"

    def generate_receipt(self):
        """Auto-generate PDF receipt using ReportLab"""
        buffer = BytesIO()
        c = canvas.Canvas(buffer)
        c.setFont("Helvetica", 16)
        c.drawString(100, 750, "College ERP Fee Receipt")
        c.setFont("Helvetica", 12)
        c.drawString(100, 700, f"Transaction ID: {self.txn_id}")
        c.drawString(100, 680, f"Student Name: {self.student.username}")
        c.drawString(100, 660, f"Email: {self.student.email}")
        c.drawString(100, 640, f"Amount Paid: ₹{self.amount}")
        c.drawString(100, 620, f"Payment Status: {self.status}")
        c.drawString(100, 600, f"Payment Date: {self.payment_date.strftime('%d-%m-%Y %H:%M')}")
        c.save()

        pdf = buffer.getvalue()
        buffer.close()
        self.receipt_pdf.save(f"{self.txn_id}.pdf", ContentFile(pdf))
        self.save()
