from django.db import models

# Create your models here.

class Student(models.Model):
    student_name = models.CharField(max_length=50)
    student_id = models.IntegerField(unique=True)
    student_age = models.IntegerField()
    student_email = models.EmailField(unique=True)
    
    