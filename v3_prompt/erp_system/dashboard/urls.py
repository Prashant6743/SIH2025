from django.urls import path
from .views import student_dashboard, staff_dashboard, admin_dashboard

urlpatterns = [
    path("student/", student_dashboard, name="student_dashboard"),
    path("staff/", staff_dashboard, name="staff_dashboard"),
    path("admin/", admin_dashboard, name="admin_dashboard"),
]
