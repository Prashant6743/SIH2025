from django.urls import path
from .views import student_fee_dashboard

urlpatterns = [
    path("student/", student_fee_dashboard, name="student_fee_dashboard"),
]
