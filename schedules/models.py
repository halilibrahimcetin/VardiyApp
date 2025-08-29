from django.db import models

class Schedule(models.Model):
    year = models.IntegerField()
    month = models.IntegerField()
    data = models.JSONField()  # Vardiya verilerini JSON olarak saklayacak
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.year}-{self.month} ({self.id})"
