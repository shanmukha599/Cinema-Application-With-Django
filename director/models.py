from django.db import models

# Create your models here.
class Director(models.Model):
    name=models.CharField(max_length=100)
    film_industry=models.CharField(max_length=100)
    country=models.CharField(max_length=100)

    def __str__(self):
        return self.name