from django.contrib import admin
from .models import HostelRoom, HostelAllocation

@admin.register(HostelRoom)
class HostelRoomAdmin(admin.ModelAdmin):
    list_display = ("room_number", "capacity", "occupied")
    search_fields = ("room_number",)

@admin.register(HostelAllocation)
class HostelAllocationAdmin(admin.ModelAdmin):
    list_display = ("student", "room", "allocation_date")
    search_fields = ("student__username", "room__room_number")
