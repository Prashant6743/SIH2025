from django import forms
from .models import FeeTransaction

class FeePaymentForm(forms.ModelForm):
    class Meta:
        model = FeeTransaction
        fields = ["amount"]
