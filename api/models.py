from django.db import models

class FuelStation(models.Model):
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=50)
    latitude = models.FloatField()
    longitude = models.FloatField()
    price = models.FloatField()

    def __str__(self):
        return f"{self.city}, {self.state}"
