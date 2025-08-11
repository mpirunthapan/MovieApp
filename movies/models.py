from django.db import models
from cloudinary.models import CloudinaryField

class Moviedata(models.Model):
        name = models.CharField(max_length=200)
        duration = models.FloatField()
        rating = models.FloatField()
        country = models.CharField(max_length=100)
        genre = models.CharField(max_length=100, blank=True, null=True)
        image = models.ImageField(upload_to='movies/', default='movies/None/Noimg.jpg')

        def __str__(self):
                return self.name    