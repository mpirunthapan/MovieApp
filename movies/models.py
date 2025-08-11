from django.db import models

class Moviedata(models.Model):
        name = models.CharField(max_length=200)
        duration = models.FloatField()
        rating = models.FloatField()
        country = models.CharField(max_length=100)
        genre = models.CharField(max_length=100, blank=True, null=True)

        def __str__(self):
                return self.name    