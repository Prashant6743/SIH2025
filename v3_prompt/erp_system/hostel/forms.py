from django import forms
from .models import HostelAllocation, HostelRoom
from accounts.models import VGPUser

class HostelAllocationForm(forms.ModelForm):
    student = forms.ModelChoiceField(queryset=VGPUser.objects.filter(role="student"))
    room = forms.ModelChoiceField(queryset=HostelRoom.objects.all())

    class Meta:
        model = HostelAllocation
        fields = ["student", "room"]
