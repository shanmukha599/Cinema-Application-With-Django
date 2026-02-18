from django.db import models

# Create your models here.
from director.models import Director


class Movie(models.Model):
    title=models.CharField(max_length=200)
    year=models.IntegerField()
    genre=models.CharField(max_length=100)

    director = models.ForeignKey(
        Director,
        on_delete=models.CASCADE,
        related_name='movies'
    )

    def __str__(self):
        return self.title