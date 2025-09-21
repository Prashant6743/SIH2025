from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("admission_id", "user", "course", "department", "admission_date")
    search_fields = ("admission_id", "user__username", "course")
    list_filter = ("department", "course")
