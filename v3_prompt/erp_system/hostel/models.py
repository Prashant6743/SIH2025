from django.db import models
from accounts.models import VGPUser

class HostelRoom(models.Model):
    room_number = models.CharField(max_length=10, unique=True)
    capacity = models.IntegerField(default=1)
    occupied = models.IntegerField(default=0)

    def __str__(self):
        return f"Room {self.room_number} ({self.occupied}/{self.capacity})"

    def is_full(self):
        return self.occupied >= self.capacity

class HostelAllocation(models.Model):
    student = models.OneToOneField(VGPUser, on_delete=models.CASCADE, limit_choices_to={"role": "student"})
    room = models.ForeignKey(HostelRoom, on_delete=models.CASCADE)
    allocation_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.username} -> {self.room.room_number}"

    def save(self, *args, **kwargs):
        if not self.room.is_full():
            super().save(*args, **kwargs)
            self.room.occupied += 1
            self.room.save()
        else:
            raise ValueError("Room is already full!")
