from django.db import models

class Booking(models.Model):
    name = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    date = models.DateField()

    def __str__(self):
        return f"{self.name} → {self.destination}"