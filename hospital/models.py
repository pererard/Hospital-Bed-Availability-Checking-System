from django.db import models

# Create your models here.

class Hospital(models.Model):
    name = models.CharField(max_length=200)
    location = models.CharField(max_length=200)

    def __str__(self):
        return self.name

class Bed(models.Model):
    hospital = models.ForeignKey(Hospital, on_delete=models.CASCADE, related_name="beds")
    bed_number = models.CharField(max_length=50)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.hospital.name} - {self.bed_number}"
