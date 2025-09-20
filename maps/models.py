from django.db import models
from django.utils import timezone

class UserLocation(models.Model):
    session_id = models.CharField(max_length=200)   # id de sesión o usuario
    latitude = models.FloatField()
    longitude = models.FloatField()
    timestamp = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.session_id} @ {self.latitude},{self.longitude} at {self.timestamp}"
