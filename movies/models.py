from django.db import models

class Movie(models.Model):
    id=models.AutoField(primary_key=True)
    title = models.CharField(max_length=255)
    genre = models.JSONField(default=list)

    def __str__(self):
        return self.title