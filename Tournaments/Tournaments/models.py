from django.db import models



class Student(models.Model):
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    birth_date = models.DateField()
    current_age = models.IntegerField(max_length=2)
    email = models.EmailField(max_length=100)