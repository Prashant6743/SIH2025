from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import VGPUser

class VGPUserSignupForm(UserCreationForm):
    ROLE_CHOICES = (
        ("student", "Student"),
        ("staff", "Staff"),
    )
    role = forms.ChoiceField(choices=ROLE_CHOICES, required=True)
    email = forms.EmailField(required=True)

    class Meta:
        model = VGPUser
        fields = ("username", "email", "role", "password1", "password2")
