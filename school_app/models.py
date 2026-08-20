from django.db import models

# Create your models here.


class student(models.Model):
    sr_no = models.IntegerField()
    firstname = models.CharField(max_length=255)
    lastname = models.CharField(max_length=255)