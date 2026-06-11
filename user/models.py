from django.db import models

# Create your models here.


class User(models.Model):
    name = models.CharField(max_length=300)
    surname = models.CharField(max_length=400)
    age = models.IntegerField()

class Post(models.Model):
    title = models.CharField(max_length=200)
    bio = models.CharField(max_length=300)    