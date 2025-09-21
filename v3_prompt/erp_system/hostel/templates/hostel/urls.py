from django.urls import path
from .views import student_hostel_view, allocate_hostel

urlpatterns = [
    path("student/", student_hostel_view, name="student_hostel"),
    path("allocate/", allocate_hostel, name="allocate_hostel"),
]
