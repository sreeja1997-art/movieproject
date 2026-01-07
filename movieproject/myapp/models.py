from django.db import models

# Create your models here.
class Movie(models.Model):
    name=models.CharField(max_length=200)
    desc=models.CharField(max_length=500)
    year=models.IntegerField()
    image=models.ImageField(upload_to='photos')

    def __str__(self):
        return self.name